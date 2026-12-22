# De objetos ORM a modelos de respuesta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Convertir objetos ORM en modelos de respuesta de Pydantic con from_attributes

## Prerrequisitos

[Transacciones, restricciones y errores de integridad](../transactions-and-integrity/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

El objeto del ORM describe la tabla, y el modelo de respuesta describe lo que el cliente puede ver. Se parecen, pero cambian por motivos distintos, así que mantenlos separados.

Con `from_attributes=True`, un modelo de Pydantic lee atributos en lugar de claves de diccionario. La ruta devuelve el objeto del ORM, y FastAPI lo convierte mediante `response_model`. Fuera de una ruta, usa `model_validate`.

La conversión también sigue las relaciones: la `category` del producto se convierte en un `CategoryOut`. Como toca `product.category`, carga esa relación en la consulta.

## Ejemplos

La tabla tiene una columna privada, `supplier_cost_cents`, que ningún modelo de respuesta menciona:

El ejemplo es el archivo `inventory-service/steps/m05/examples/orm_to_response_models.py`:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import ForeignKey, select
from sqlalchemy.orm import Mapped, joinedload, mapped_column, relationship

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]
    supplier_cost_cents: Mapped[int]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"))
    category: Mapped[Category] = relationship()


class FromOrm(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class CategoryOut(FromOrm):
    name: str


class ProductOut(FromOrm):
    sku: str
    name: str
    category: CategoryOut


app = FastAPI(title="ORM to response models", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m", supplier_cost_cents=430, category=Category(name="cables")),
    Product(sku="LMP-001", name="Desk lamp", supplier_cost_cents=3100, category=Category(name="lighting")),
]))


@app.get("/products", response_model=list[ProductOut])
def list_products(session: SessionDep):
    return session.scalars(select(Product).options(joinedload(Product.category)).order_by(Product.id)).all()


@app.get("/products/{sku}/label")
def read_label(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return ProductOut.model_validate(product).model_dump(include={"sku", "name"})
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn orm_to_response_models:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl http://127.0.0.1:8000/products/CBL-001/label
curl -i http://127.0.0.1:8000/products/ZZZ-999/label
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":{"name":"cables"}},{"sku":"LMP-001","name":"Desk lamp","category":{"name":"lighting"}}]

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m"}

404 application/json
{"detail":"Product not found."}
```

El costo del proveedor nunca salió, porque la respuesta contiene solo lo que declara el modelo. La categoría llegó como un objeto dentro de cada producto.

## Errores comunes

Un error que dice que la entrada debería ser un diccionario válido: falta `from_attributes`. Una lista lenta: la conversión cargó cada relación por separado. Devolver el objeto del ORM sin modelo de respuesta: FastAPI puede enviar todas las columnas cargadas, incluidas las privadas.

## Seguridad

El modelo de respuesta es la lista de lo que tiene permiso para salir. Una nueva columna privada en la tabla sigue siendo privada hasta que alguien la añada al modelo a propósito.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crea `schemas.py` con `NewProduct`, `ProductOut` y `ProductDetail`, que añade los movimientos. Úsalos como `response_model`, devuelve objetos del ORM y elimina los diccionarios que construías a mano.

## Resumen

Un modelo para la tabla y otro para la respuesta, unidos por `from_attributes`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Transacciones, restricciones y errores de integridad](../transactions-and-integrity/README.es.md) · [Siguiente: Migraciones con Alembic](../alembic-migrations/README.es.md)
