# From ORM Objects to Response Models

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Convert ORM objects into Pydantic response models with from_attributes

## Prerequisites

[Transactions, Constraints and Integrity Errors](../transactions-and-integrity/README.md), with the environment active and the terminal in the repository folder.

## Concepts

The ORM object describes the table, and the response model describes what the client may see. They look alike, but they change for different reasons, so keep them separate.

With `from_attributes=True`, a Pydantic model reads attributes instead of dictionary keys. The route returns the ORM object, and FastAPI converts it through `response_model`. Outside a route, use `model_validate`.

The conversion follows the relationships too: the `category` of the product becomes a `CategoryOut`. Because it touches `product.category`, load that relationship in the query.

## Examples

The table has a private column, `supplier_cost_cents`, that no response model mentions:

The example is the file `inventory-service/steps/m05/examples/orm_to_response_models.py`:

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

Run the example in one terminal:

```bash
python -m uvicorn orm_to_response_models:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products
curl http://127.0.0.1:8000/products/CBL-001/label
curl -i http://127.0.0.1:8000/products/ZZZ-999/label
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":{"name":"cables"}},{"sku":"LMP-001","name":"Desk lamp","category":{"name":"lighting"}}]

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m"}

404 application/json
{"detail":"Product not found."}
```

The cost of the supplier never left, because the response contains only what the model declares. The category arrived as an object inside each product.

## Common errors

An error saying that the input should be a valid dictionary: `from_attributes` is missing. A slow list: the conversion loaded each relationship separately. Returning the ORM object without a response model: FastAPI may send every loaded column, including the private ones.

## Safety

The response model is the list of what is allowed to leave. A new private column in the table stays private until someone adds it to the model on purpose.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Create `schemas.py` with `NewProduct`, `ProductOut` and `ProductDetail`, which adds the movements. Use them as `response_model`, return ORM objects and remove the dictionaries you were building by hand.

## Summary

One model for the table and another for the response, connected by `from_attributes`.

## Navigation

[Guide](../../../README.md) · [Previous: Transactions, Constraints and Integrity Errors](../transactions-and-integrity/README.md) · [Next: Migrations with Alembic](../alembic-migrations/README.md)
