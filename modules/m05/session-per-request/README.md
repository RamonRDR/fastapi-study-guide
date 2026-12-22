# One Session per Request

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Provide one session per request with a yield dependency and always close it

## Prerequisites

[Declarative ORM Models](../orm-models/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A session is the work area of the ORM. It loads objects, notices the changes and sends them to the database in a transaction. The engine is one for the whole application; the session is short and belongs to one request.

The dependency with `yield` fits here: it opens the session, hands it to the route and, at the end, `with` closes it and returns the connection to the pool, even after an error. What was not confirmed with `commit` is undone.

`SessionDep` gives a name to the declaration. The next examples of this module reuse the file `database.py`.

## Examples

The route receives the session and only makes its query:

The example is the file `inventory-service/steps/m05/examples/session_per_request.py`:

```python
from fastapi import FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]


app = FastAPI(title="Session per request", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m"),
    Product(sku="LMP-001", name="Desk lamp"),
]))


@app.get("/products/{sku}")
def read_product(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return {"id": product.id, "sku": product.sku, "name": product.name}
```

`inventory-service/steps/m05/examples/database.py`:

```python
"""Engine, base class and session shared by the next examples."""
import os
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends
from sqlalchemy import MetaData, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))
SessionLocal = sessionmaker(engine)


class Base(DeclarativeBase):
    pass


@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, record):
    connection.execute("PRAGMA foreign_keys = ON")


def get_session():
    with SessionLocal() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def practice_tables(make_rows):
    """Lifespan for practice only: every start deletes all tables and creates the rows again."""
    @asynccontextmanager
    async def lifespan(app):
        old = MetaData()
        old.reflect(engine)
        old.drop_all(engine)
        Base.metadata.create_all(engine)
        with SessionLocal.begin() as session:
            session.add_all(make_rows())
        yield
        engine.dispose()
    return lifespan
```

Run the example in one terminal:

```bash
python -m uvicorn session_per_request:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl http://127.0.0.1:8000/products/LMP-001
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m"}

200 application/json
{"id":2,"sku":"LMP-001","name":"Desk lamp"}

404 application/json
{"detail":"Product not found."}
```

Each request had its own session. In the 404, `HTTPException` ended the route and the session was closed in the same way.

## Common errors

One global session for everybody: requests mix their changes, and the session is not safe for simultaneous use. Forgetting `commit` after writing: the answer looks right, but the data is not saved. Opening a session inside each function: the parts of one operation no longer share a transaction.

## Safety

SQLite checks foreign keys only when asked, on each connection; that is the reason for the PRAGMA in `database.py`. The function `practice_tables` deletes every table when the server starts: it is only for these examples and must not go into a real application.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Put `SessionLocal`, `get_session` and `SessionDep` in your `database.py`, with the PRAGMA for foreign keys. Make GET /products/{sku} read the product through the session. The table is still empty, so expect 404.

## Summary

One engine per application, one session per request, always closed by the dependency.

## Navigation

[Guide](../../../README.md) · [Previous: Declarative ORM Models](../orm-models/README.md) · [Next: CRUD with select, insert, update and delete](../crud-statements/README.md)
