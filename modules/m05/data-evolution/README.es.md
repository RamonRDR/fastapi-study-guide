# Evolucionar datos con seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Planificar migraciones aditivas y rellenos de datos que no rompen a los clientes en uso

## Prerrequisitos

[Migraciones con Alembic](../alembic-migrations/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Mientras se publica una versión nueva, servidores antiguos y nuevos usan la misma base de datos durante un tiempo, y los clientes tardan aún más en cambiar. Una migración que elimina o renombra una columna los rompe de inmediato.

El camino seguro tiene tres pasos. Expandir: añadir la columna nueva, opcional o con valor por defecto. Rellenar: copiar los datos antiguos y hacer que el servicio escriba las dos. Contraer: eliminar la columna antigua solo cuando ya nadie la lee.

En el ejemplo, `price`, un número decimal en coma flotante, da paso a `price_cents`, un entero. La API sigue el mismo camino y responde con los dos campos durante un tiempo.

## Ejemplos

El servicio en medio del cambio, la migración que expande y rellena y la que contrae:

El ejemplo es el archivo `inventory-service/steps/m05/examples/data_evolution.py`:

```python
import os
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///migrations.db"))
app = FastAPI(title="Data evolution")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    price: Mapped[float]
    price_cents: Mapped[int | None]


class NewProduct(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    price_cents: int = Field(ge=0)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def show(product: Product) -> dict:
    # Rows written by the previous version of the service may still have no price_cents.
    cents = product.price_cents if product.price_cents is not None else round(product.price * 100)
    return {"id": product.id, "name": product.name, "price": cents / 100, "price_cents": cents}


@app.get("/products")
def list_products(session: SessionDep):
    return [show(product) for product in session.scalars(select(Product).order_by(Product.id))]


@app.post("/products", status_code=201)
def create_product(data: NewProduct, session: SessionDep):
    # Write both columns until no client and no other server reads the old one.
    product = Product(name=data.name, price=data.price_cents / 100, price_cents=data.price_cents)
    session.add(product)
    session.commit()
    return show(product)
```

`inventory-service/steps/m05/examples/migrations/versions/0002_add_price_cents.py`:

```python
"""add price_cents and fill it from price"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.add_column("product", sa.Column("price_cents", sa.Integer(), nullable=True))
    op.execute("UPDATE product SET price_cents = CAST(ROUND(price * 100) AS INTEGER) WHERE price_cents IS NULL")


def downgrade() -> None:
    op.drop_column("product", "price_cents")
```

`inventory-service/steps/m05/examples/migrations/versions/0003_remove_price.py`:

```python
"""require price_cents and remove price"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"


def upgrade() -> None:
    # Servers of the previous version may have written rows after migration 0002.
    op.execute("UPDATE product SET price_cents = CAST(ROUND(price * 100) AS INTEGER) WHERE price_cents IS NULL")
    with op.batch_alter_table("product") as table:
        table.alter_column("price_cents", existing_type=sa.Integer(), nullable=False)
        table.drop_column("price")


def downgrade() -> None:
    op.add_column("product", sa.Column("price", sa.Float(), nullable=True))
    op.execute("UPDATE product SET price = price_cents / 100.0")
    with op.batch_alter_table("product") as table:
        table.alter_column("price", existing_type=sa.Float(), nullable=False)
        table.alter_column("price_cents", existing_type=sa.Integer(), nullable=True)
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m05/requests/priced-product.json`:

```json
{
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

Ejecuta estos comandos en este orden. Cada uno va seguido de su salida:

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade 0002
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add price_cents and fill it from price
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn data_evolution:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/priced-product.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
[{"id":1,"name":"USB-C cable 1 m","price":12.9,"price_cents":1290},{"id":2,"name":"Desk lamp","price":89.9,"price_cents":8990}]

201 application/json
{"id":3,"name":"HDMI cable 2 m","price":24.9,"price_cents":2490}
```

Las filas antiguas recibieron su precio en centavos, y el producto nuevo escribió las dos columnas. Un cliente que solo conoce `price` sigue funcionando. La migración 0003 no se aplicó: es el último paso, y esta versión del servicio dejaría de funcionar después de ella, porque todavía usa `price`. Rellena la columna una vez más antes de hacerla obligatoria, ya que un servidor antiguo puede haber escrito filas después de la 0002.

## Errores comunes

Una columna nueva obligatoria sin valor por defecto: las filas que ya existen hacen fallar la migración. Expandir y contraer en la misma versión: los servidores antiguos se rompen. Rellenar millones de filas en un único UPDATE: la tabla queda bloqueada, así que hazlo por lotes. Recrear una tabla en SQLite con las claves foráneas activadas: las tablas que se refieren a ella pueden impedir el cambio.

## Seguridad

Antes de contraer, comprueba en los logs que nadie usa el campo antiguo y guarda una copia de seguridad: el `downgrade` de la 0003 recrea `price` a partir de los centavos, pero no toda eliminación se puede deshacer.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Añade `min_quantity` a tu `Product`, obligatoria y con `server_default="0"`, inclúyela en los modelos de `schemas.py` y crea la segunda migración:

```bash
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini revision --autogenerate --rev-id 0002 -m "add min_quantity"
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini upgrade head
```

Los productos que ya habías creado deben aparecer con 0, sin que los toques.

La solución necesita primero sus tablas. Créalas y comprueba que los modelos y las migraciones coinciden:

```bash
python -m alembic -c inventory-service/steps/m05/solution/migrations/alembic.ini upgrade head
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product and movement
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add min_quantity
```

```bash
python -m alembic -c inventory-service/steps/m05/solution/migrations/alembic.ini check
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
No new upgrade operations detected.
```

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/practice-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/practice-product.json"
curl -i -X POST http://127.0.0.1:8000/products/CBL-002/movements -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/entry.json"
curl -i -X POST http://127.0.0.1:8000/products/CBL-002/movements -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/exit.json"
curl http://127.0.0.1:8000/products/CBL-002
curl -i -X DELETE http://127.0.0.1:8000/products/CBL-002
curl http://127.0.0.1:8000/products
```

Las respuestas, en orden:

```text
201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":0,"min_quantity":0}

409 application/json
{"detail":"This SKU already exists."}

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":30,"min_quantity":0,"movements":[{"id":1,"change":30}]}

409 application/json
{"detail":"Not enough stock."}

200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":30,"min_quantity":0,"movements":[{"id":1,"change":30}]}

409 application/json
{"detail":"This product has movements."}

200 application/json
[{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":30,"min_quantity":0}]
```

## Resumen

Expande, rellena y solo entonces contrae, siempre con la versión antigua y la nueva funcionando al mismo tiempo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Migraciones con Alembic](../alembic-migrations/README.es.md)
