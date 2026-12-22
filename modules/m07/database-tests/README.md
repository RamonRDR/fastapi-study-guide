# Testing with an Isolated Database

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run tests against an isolated SQLite database that is reset between tests

## Prerequisites

[Dependency Overrides](../dependency-overrides/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A test with a database needs a known start. The simplest way is a new database for each test. SQLite in memory is created in milliseconds and disappears at the end.

In memory, each connection would have its own database. `StaticPool` keeps only one connection, shared by the test and the application, and `check_same_thread` allows FastAPI to use it in its threads.

The override of `get_session` gives a new session to each request, as in production. The test looks at the result with another session, so it sees only what was really saved.

## Examples

The application is similar to the one in module M05. The tests never open `practice.db`:

The example is the file `inventory-service/steps/m07/examples/test_stock.py`:

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from stock_app import Base, Product, app, get_session


@pytest.fixture
def engine():
    # A new database in memory for each test. StaticPool keeps its only connection open.
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Product(sku="CBL-001", quantity=5))
        session.commit()
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine):
    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_exit_is_saved(client, engine):
    assert client.post("/products/CBL-001/exits/2").json() == {"sku": "CBL-001", "quantity": 3}
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 3


def test_each_test_starts_with_the_same_data(client):
    assert client.get("/products").json() == [{"sku": "CBL-001", "quantity": 5}]


def test_refused_exit_changes_nothing(client, engine):
    response = client.post("/products/CBL-001/exits/6")
    assert (response.status_code, response.json()) == (409, {"detail": "There is not enough stock."})
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 5


def test_negative_exit_is_not_an_entry(client):
    assert client.post("/products/CBL-001/exits/-2").status_code == 422
    assert client.get("/products").json() == [{"sku": "CBL-001", "quantity": 5}]
```

`inventory-service/steps/m07/examples/stock_app.py`:

```python
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path
from sqlalchemy import CheckConstraint, create_engine, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

app = FastAPI(title="Stock")
engine = create_engine("sqlite:///practice.db")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    __table_args__ = (CheckConstraint("quantity >= 0", name="quantity_not_negative"),)
    sku: Mapped[str] = mapped_column(primary_key=True)
    quantity: Mapped[int]


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session


Database = Annotated[Session, Depends(get_session)]


@app.get("/products")
def list_products(session: Database):
    return [{"sku": p.sku, "quantity": p.quantity} for p in session.scalars(select(Product).order_by(Product.sku))]


@app.post("/products/{sku}/exits/{quantity}")
def take(sku: str, quantity: Annotated[int, Path(ge=1)], session: Database):
    product = session.get(Product, sku)
    if product is None:
        raise HTTPException(404, "Product not found.")
    product.quantity -= quantity
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "There is not enough stock.") from None
    return {"sku": sku, "quantity": product.quantity}
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_stock.py
```

```text
.... [100%]
4 passed
```

## Expected results

The first test took 2 units, and the second one still found 5: each one received its own database. The third confirms that the refused exit changed nothing, and the last one that a negative exit is not accepted as an entry.

## Common errors

The error "no such table": the tables were created in another connection; use `StaticPool`. Checking with the same session of the request: it may show an object that was not saved. Sharing a database between tests: the order starts to matter.

## Safety

The dangerous error is a test that deletes production data. The address of the test database is fixed in the fixture, and no test reads the address of the application. SQLite accepts some things that another database refuses, so run part of the tests on the same database that production uses.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Create the fixtures `engine` and `client` for `main.py`. Do not use `with TestClient(app)`, because the lifespan would create the tables in the real file. Test that an exit is saved and that a refused exit changes nothing.

## Summary

A new database for each test, and another session to check what was saved.

## Navigation

[Guide](../../../README.md) · [Previous: Dependency Overrides](../dependency-overrides/README.md) · [Next: Testing Authentication and Authorization](../testing-auth/README.md)
