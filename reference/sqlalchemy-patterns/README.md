# SQLAlchemy Patterns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the SQLAlchemy Patterns category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## DeclarativeBase and Mapped

Describes a table with a class. `Mapped[str]` is NOT NULL, and `Mapped[str | None]` accepts NULL.

Signature:

```text
mapped_column(type, primary_key=..., unique=..., index=...)
```

```python
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(String(7), primary_key=True)
    note: Mapped[str | None]


columns = Product.__table__.columns
assert (columns["sku"].nullable, columns["note"].nullable) == (False, True)
```

Lesson: [Declarative ORM Models](../../modules/m05/orm-models/README.md)

## select and scalars

Reads objects. Always define the order when the client sees a list or pages.

Signature:

```text
select(Model).where(condition).order_by(column)
```

```python
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(primary_key=True)


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.add_all([Product(sku="LMP-001"), Product(sku="CBL-001")])
    session.commit()
    found = session.scalars(select(Product).order_by(Product.sku)).all()
    assert [product.sku for product in found] == ["CBL-001", "LMP-001"]
engine.dispose()
```

Lesson: [CRUD with select, insert, update and delete](../../modules/m05/crud-statements/README.md)

## session.get

Reads one object by its primary key and returns None when it does not exist.

Signature:

```text
get(entity, ident, options=...)
```

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(primary_key=True)


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    assert session.get(Product, "XXX-999") is None
engine.dispose()
```

Lesson: [Testing with an Isolated Database](../../modules/m07/database-tests/README.md)

## Session per request

A dependency with `yield` gives one session to each request and closes it at the end.

Signature:

```text
Session(engine)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

app = FastAPI()
engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})


def get_session():
    with Session(engine) as session:
        yield session


@app.get("/one")
def one(session: Annotated[Session, Depends(get_session)]):
    return session.scalar(text("SELECT 1"))


assert TestClient(app).get("/one").json() == 1
engine.dispose()
```

Lesson: [One Session per Request](../../modules/m05/session-per-request/README.md)

## update with an expression

Calculates in the database, so that two requests at the same time do not lose a change. `rowcount` tells whether the condition was true.

Signature:

```text
update(Model).where(condition).values(column=Model.column + n)
```

```python
from sqlalchemy import create_engine, update
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(primary_key=True)
    quantity: Mapped[int]


def take(session, amount):
    change = update(Product).where(Product.sku == "CBL-001", Product.quantity >= amount)
    return session.execute(change.values(quantity=Product.quantity - amount)).rowcount


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.add(Product(sku="CBL-001", quantity=5))
    session.commit()
    assert take(session, 3) == 1
    assert take(session, 3) == 0
engine.dispose()
```

Lesson: [Transactions, Constraints and Integrity Errors](../../modules/m05/transactions-and-integrity/README.md)

## IntegrityError

Raised when a constraint refuses the change. Undo the transaction with `rollback` and answer 409.

Signature:

```text
IntegrityError
```

```python
import pytest
from sqlalchemy import create_engine, insert
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(primary_key=True)


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.execute(insert(Product).values(sku="CBL-001"))
    with pytest.raises(IntegrityError):
        session.execute(insert(Product).values(sku="CBL-001"))
    session.rollback()
engine.dispose()
```

Lesson: [Transactions, Constraints and Integrity Errors](../../modules/m05/transactions-and-integrity/README.md)

## selectinload

Loads the related objects of the whole list with one more query, instead of one query per item.

Signature:

```text
selectinload(Model.relationship)
```

```python
from sqlalchemy import ForeignKey, create_engine, event, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    id: Mapped[int] = mapped_column(primary_key=True)
    tags: Mapped[list["Tag"]] = relationship()


class Tag(Base):
    __tablename__ = "tag"
    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id"))


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.add_all([Product(tags=[Tag(), Tag()]) for _ in range(5)])
    session.commit()
queries = []
event.listen(engine, "before_cursor_execute", lambda *args: queries.append(args[2]))
with Session(engine) as session:
    products = session.scalars(select(Product).options(selectinload(Product.tags))).all()
    assert sum(len(product.tags) for product in products) == 10
assert len(queries) == 2
engine.dispose()
```

Lesson: [Relationships and Loading Strategies](../../modules/m05/relationships/README.md)

## from_attributes

Lets a Pydantic model read the attributes of an ORM object. Only the fields of the output model leave.

Signature:

```text
ConfigDict(from_attributes=...)
```

```python
from types import SimpleNamespace

from pydantic import BaseModel, ConfigDict


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    sku: str


row = SimpleNamespace(sku="CBL-001", cost_cents=700)  # It stands for an ORM object.
assert ProductOut.model_validate(row).model_dump() == {"sku": "CBL-001"}
```

Lesson: [From ORM Objects to Response Models](../../modules/m05/orm-to-response-models/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Testing Utilities](../testing-utilities/README.md) · [Next: Uvicorn Options](../uvicorn-options/README.md)
