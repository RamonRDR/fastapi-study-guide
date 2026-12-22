# Patrones de SQLAlchemy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Patrones de SQLAlchemy por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## DeclarativeBase and Mapped

Describe una tabla con una clase. `Mapped[str]` es NOT NULL, y `Mapped[str | None]` acepta NULL.

Firma:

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

Lección: [Modelos ORM declarativos](../../modules/m05/orm-models/README.es.md)

## select and scalars

Lee objetos. Define siempre el orden cuando el cliente ve una lista o páginas.

Firma:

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

Lección: [CRUD con select, insert, update y delete](../../modules/m05/crud-statements/README.es.md)

## session.get

Lee un objeto por su clave primaria y devuelve None cuando no existe.

Firma:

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

Lección: [Probar con una base de datos aislada](../../modules/m07/database-tests/README.es.md)

## Session per request

Una dependencia con `yield` da una sesión a cada solicitud y la cierra al final.

Firma:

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

Lección: [Una sesión por solicitud](../../modules/m05/session-per-request/README.es.md)

## update with an expression

Calcula en la base de datos, para que dos solicitudes al mismo tiempo no pierdan un cambio. `rowcount` dice si la condición era verdadera.

Firma:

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

Lección: [Transacciones, restricciones y errores de integridad](../../modules/m05/transactions-and-integrity/README.es.md)

## IntegrityError

Se lanza cuando una restricción rechaza el cambio. Deshaz la transacción con `rollback` y responde 409.

Firma:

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

Lección: [Transacciones, restricciones y errores de integridad](../../modules/m05/transactions-and-integrity/README.es.md)

## selectinload

Carga los objetos relacionados de toda la lista con una consulta más, en lugar de una consulta por elemento.

Firma:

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

Lección: [Relaciones y estrategias de carga](../../modules/m05/relationships/README.es.md)

## from_attributes

Permite que un modelo de Pydantic lea los atributos de un objeto del ORM. Solo salen los campos del modelo de salida.

Firma:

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

Lección: [De objetos ORM a modelos de respuesta](../../modules/m05/orm-to-response-models/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Utilidades de prueba](../testing-utilities/README.es.md) · [Siguiente: Opciones de uvicorn](../uvicorn-options/README.es.md)
