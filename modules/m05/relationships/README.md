# Relationships and Loading Strategies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Model one-to-many relationships and avoid N+1 queries with loading strategies

## Prerequisites

[CRUD with select, insert, update and delete](../crud-statements/README.md), with the environment active and the terminal in the repository folder.

## Concepts

One category has many products. In the database, the product keeps the `category_id`, a foreign key. In Python, `relationship` gives you `category.products` and `product.category`, and `back_populates` keeps the two sides in agreement.

By default the related objects are loaded only when you touch them. That is convenient, but in a list it means one query for the list and one more for each item: the N+1 problem.

`selectinload` asks for all the related objects in a single second query. For a many-to-one side, such as `product.category`, `joinedload` brings everything in one query with a JOIN.

## Examples

The same list with the two forms of loading, and a counter of queries in the session:

The example is the file `inventory-service/steps/m05/examples/relationships.py`:

```python
from typing import Literal

from fastapi import FastAPI
from sqlalchemy import ForeignKey, event, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship, selectinload

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    products: Mapped[list["Product"]] = relationship(back_populates="category", order_by="Product.id")


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"), index=True)
    category: Mapped[Category] = relationship(back_populates="products")


app = FastAPI(title="Relationships", lifespan=practice_tables(lambda: [
    Category(name="cables", products=[Product(name="USB-C cable 1 m"), Product(name="HDMI cable 2 m")]),
    Category(name="lighting", products=[Product(name="Desk lamp")]),
    Category(name="tools", products=[]),
]))


@event.listens_for(Session, "do_orm_execute")
def count_queries(state):
    state.session.info["queries"] = state.session.info.get("queries", 0) + 1


@app.get("/categories")
def list_categories(session: SessionDep, loading: Literal["lazy", "selectin"] = "lazy"):
    query = select(Category).order_by(Category.id)
    if loading == "selectin":
        query = query.options(selectinload(Category.products))
    categories = {c.name: [p.name for p in c.products] for c in session.scalars(query)}
    return {"queries": session.info["queries"], "categories": categories}
```

Run the example in one terminal:

```bash
python -m uvicorn relationships:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/categories
curl "http://127.0.0.1:8000/categories?loading=selectin"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"queries":4,"categories":{"cables":["USB-C cable 1 m","HDMI cable 2 m"],"lighting":["Desk lamp"],"tools":[]}}

200 application/json
{"queries":2,"categories":{"cables":["USB-C cable 1 m","HDMI cable 2 m"],"lighting":["Desk lamp"],"tools":[]}}
```

The content is the same, but there were 4 queries against 2. With 100 categories it would be 101 against 2.

## Common errors

Not noticing the N+1 because the practice table is small: count the queries, as here, or turn on `create_engine(..., echo=True)`. Loading everything always: load only what the answer uses. Using a relationship after the session was closed: SQLAlchemy raises DetachedInstanceError.

## Safety

A list that loads its relationships without a limit can bring half of the database. Keep the paging even with an efficient loading strategy.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Create the model `Movement`, with `product_id` as an indexed foreign key and `change`, and connect it to `Product`. Make GET /products/{sku} include the movements, loaded with `selectinload`. When you restart, `create_all` creates the table that is missing.

## Summary

The foreign key stores the link, `relationship` navigates it, and the loading strategy decides how many queries are made.

## Navigation

[Guide](../../../README.md) · [Previous: CRUD with select, insert, update and delete](../crud-statements/README.md) · [Next: Transactions, Constraints and Integrity Errors](../transactions-and-integrity/README.md)
