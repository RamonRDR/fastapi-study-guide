# CRUD with select, insert, update and delete

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Implement create, read, update and delete with SQLAlchemy 2.x statements

## Prerequisites

[One Session per Request](../session-per-request/README.md), with the environment active and the terminal in the repository folder.

## Concepts

SQLAlchemy has one function for each SQL command: `select`, `insert`, `update` and `delete`. You build the statement, and the session executes it.

`session.execute` returns rows; `session.scalars` returns the objects of the first column; `session.scalar` returns a single value. `returning` brings back what the database generated, such as the new `id`.

For writes, `rowcount` tells how many rows were changed. Zero means that nothing had that identifier, so the answer is 404. Finish every write with `commit`.

## Examples

The four operations on one table:

The example is the file `inventory-service/steps/m05/examples/crud_statements.py`:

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

The request body is in the file `inventory-service/steps/m05/requests/product.json`:

```json
{
  "name": "HDMI cable 2 m",
  "quantity": 40
}
```

Run the example in one terminal:

```bash
python -m uvicorn crud_statements:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/product.json"
curl -X PUT http://127.0.0.1:8000/products/1 -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/product.json"
curl -i -X DELETE http://127.0.0.1:8000/products/2
curl -i -X DELETE http://127.0.0.1:8000/products/2
curl http://127.0.0.1:8000/products
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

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

The new product received `id` 2 from the database. The second DELETE changed no row and got 404. The final list shows the replaced product.

## Common errors

An `update` or `delete` without `where`: it reaches the whole table. Reading a row first just to know whether it exists: `rowcount` answers with a single command. A list without `order_by`: the database does not promise any order.

## Safety

SQLAlchemy sends the values of `where` and `values` as parameters, so they are not open to injection. The danger returns if you put client text inside `text(...)`.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Change GET /products and POST /products to the database and add DELETE /products/{sku}, which answers 204 or 404. Create a product, stop the server, start it again and confirm that the product is still there.

## Summary

Build the statement, execute it in the session, look at `rowcount` and confirm with `commit`.

## Navigation

[Guide](../../../README.md) · [Previous: One Session per Request](../session-per-request/README.md) · [Next: Relationships and Loading Strategies](../relationships/README.md)
