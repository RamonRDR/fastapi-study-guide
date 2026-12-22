# Evolving Data Safely

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Plan additive migrations and data backfills that do not break running clients

## Prerequisites

[Migrations with Alembic](../alembic-migrations/README.md), with the environment active and the terminal in the repository folder.

## Concepts

While a new version is being published, old and new servers use the same database for some time, and clients take longer still to change. A migration that removes or renames a column breaks them immediately.

The safe way has three steps. Expand: add the new column, optional or with a default. Fill: copy the old data and make the service write both. Contract: remove the old column only when nobody reads it any more.

In the example, `price`, a decimal number in floating point, gives way to `price_cents`, an integer. The API follows the same path and answers with both fields for a while.

## Examples

The service in the middle of the change, the migration that expands and fills, and the one that contracts:

The example is the file `inventory-service/steps/m05/examples/data_evolution.py`:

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

The request body is in the file `inventory-service/steps/m05/requests/priced-product.json`:

```json
{
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

Run these commands in this order. Each one is followed by its output:

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade 0002
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add price_cents and fill it from price
```

Run the example in one terminal:

```bash
python -m uvicorn data_evolution:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/priced-product.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
[{"id":1,"name":"USB-C cable 1 m","price":12.9,"price_cents":1290},{"id":2,"name":"Desk lamp","price":89.9,"price_cents":8990}]

201 application/json
{"id":3,"name":"HDMI cable 2 m","price":24.9,"price_cents":2490}
```

The old rows received their price in cents, and the new product wrote both columns. A client that knows only `price` continues to work. Migration 0003 was not applied: it is the last step, and this version of the service would stop working after it, because it still uses `price`. It fills the column once more before requiring it, since an old server may have written rows after 0002.

## Common errors

A new required column without a default: the rows that already exist make the migration fail. Expanding and contracting in the same release: the old servers break. Filling millions of rows in a single UPDATE: the table stays locked, so do it in batches. Recreating a table in SQLite with foreign keys on: tables that refer to it may block the change.

## Safety

Before contracting, check in the logs that no one uses the old field, and keep a backup: `downgrade` of 0003 recreates `price` from the cents, but not every removal can be undone.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Add `min_quantity` to your `Product`, required and with `server_default="0"`, include it in the models of `schemas.py` and create the second migration:

```bash
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini revision --autogenerate --rev-id 0002 -m "add min_quantity"
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini upgrade head
```

The products you had already created should appear with 0, without being touched.

The solution needs its tables first. Create them and check that the models and the migrations agree:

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

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/practice-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/practice-product.json"
curl -i -X POST http://127.0.0.1:8000/products/CBL-002/movements -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/entry.json"
curl -i -X POST http://127.0.0.1:8000/products/CBL-002/movements -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/exit.json"
curl http://127.0.0.1:8000/products/CBL-002
curl -i -X DELETE http://127.0.0.1:8000/products/CBL-002
curl http://127.0.0.1:8000/products
```

The responses, in order:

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

## Summary

Expand, fill and only then contract, always with old and new versions working at the same time.

## Navigation

[Guide](../../../README.md) · [Previous: Migrations with Alembic](../alembic-migrations/README.md)
