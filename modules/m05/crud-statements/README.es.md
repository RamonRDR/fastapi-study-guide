# CRUD con select, insert, update y delete

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Implementar creación, lectura, actualización y borrado con statements de SQLAlchemy 2.x

## Prerrequisitos

[Una sesión por solicitud](../session-per-request/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

SQLAlchemy tiene una función para cada comando SQL: `select`, `insert`, `update` y `delete`. Construyes el statement, y la sesión lo ejecuta.

`session.execute` devuelve filas; `session.scalars` devuelve los objetos de la primera columna; `session.scalar` devuelve un único valor. `returning` trae de vuelta lo que generó la base de datos, como el nuevo `id`.

En las escrituras, `rowcount` dice cuántas filas cambiaron. Cero significa que nada tenía ese identificador, así que la respuesta es 404. Termina toda escritura con `commit`.

## Ejemplos

Las cuatro operaciones en una tabla:

El ejemplo es el archivo `inventory-service/steps/m05/examples/crud_statements.py`:

```python
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field
from sqlalchemy import delete, insert, select, update
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    quantity: Mapped[int]


class ProductData(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(ge=0)


app = FastAPI(title="CRUD", lifespan=practice_tables(lambda: [Product(name="USB-C cable 1 m", quantity=120)]))


@app.get("/products")
def list_products(session: SessionDep):
    rows = session.execute(select(Product.id, Product.name, Product.quantity).order_by(Product.id))
    return [dict(row) for row in rows.mappings()]


@app.post("/products", status_code=201)
def create_product(data: ProductData, session: SessionDep):
    product_id = session.scalar(insert(Product).values(**data.model_dump()).returning(Product.id))
    session.commit()
    return {"id": product_id, **data.model_dump()}


@app.put("/products/{product_id}")
def replace_product(product_id: int, data: ProductData, session: SessionDep):
    result = session.execute(update(Product).where(Product.id == product_id).values(**data.model_dump()))
    if result.rowcount == 0:
        raise HTTPException(404, "Product not found.")
    session.commit()
    return {"id": product_id, **data.model_dump()}


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, session: SessionDep):
    result = session.execute(delete(Product).where(Product.id == product_id))
    if result.rowcount == 0:
        raise HTTPException(404, "Product not found.")
    session.commit()
    return Response(status_code=204)
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m05/requests/product.json`:

```json
{
  "name": "HDMI cable 2 m",
  "quantity": 40
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn crud_statements:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/product.json"
curl -X PUT http://127.0.0.1:8000/products/1 -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/product.json"
curl -i -X DELETE http://127.0.0.1:8000/products/2
curl -i -X DELETE http://127.0.0.1:8000/products/2
curl http://127.0.0.1:8000/products
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
[{"id":1,"name":"USB-C cable 1 m","quantity":120}]

201 application/json
{"id":2,"name":"HDMI cable 2 m","quantity":40}

200 application/json
{"id":1,"name":"HDMI cable 2 m","quantity":40}

204

404 application/json
{"detail":"Product not found."}

200 application/json
[{"id":1,"name":"HDMI cable 2 m","quantity":40}]
```

El nuevo producto recibió de la base de datos el `id` 2. El segundo DELETE no cambió ninguna fila y recibió 404. La lista final muestra el producto reemplazado.

## Errores comunes

Un `update` o `delete` sin `where`: alcanza la tabla entera. Leer una fila antes solo para saber si existe: `rowcount` responde con un único comando. Una lista sin `order_by`: la base de datos no promete ningún orden.

## Seguridad

SQLAlchemy envía los valores de `where` y `values` como parámetros, así que no quedan abiertos a inyección. El peligro vuelve si pones texto del cliente dentro de `text(...)`.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Pasa GET /products y POST /products a la base de datos y añade DELETE /products/{sku}, que responde 204 o 404. Crea un producto, detén el servidor, inícialo de nuevo y confirma que el producto sigue ahí.

## Resumen

Construye el statement, ejecútalo en la sesión, mira `rowcount` y confirma con `commit`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una sesión por solicitud](../session-per-request/README.es.md) · [Siguiente: Relaciones y estrategias de carga](../relationships/README.es.md)
