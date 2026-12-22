# Padrões do SQLAlchemy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Padrões do SQLAlchemy por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## DeclarativeBase and Mapped

Descreve uma tabela com uma classe. `Mapped[str]` é NOT NULL, e `Mapped[str | None]` aceita NULL.

Assinatura:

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

Lição: [Modelos ORM declarativos](../../modules/m05/orm-models/README.pt-BR.md)

## select and scalars

Lê objetos. Sempre defina a ordem quando o cliente vê uma lista ou páginas.

Assinatura:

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

Lição: [CRUD com select, insert, update e delete](../../modules/m05/crud-statements/README.pt-BR.md)

## session.get

Lê um objeto pela chave primária e devolve None quando ele não existe.

Assinatura:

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

Lição: [Testando com um banco isolado](../../modules/m07/database-tests/README.pt-BR.md)

## Session per request

Uma dependência com `yield` dá uma sessão a cada requisição e a fecha no fim.

Assinatura:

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

Lição: [Uma sessão por requisição](../../modules/m05/session-per-request/README.pt-BR.md)

## update with an expression

Calcula no banco, para que duas requisições ao mesmo tempo não percam uma mudança. `rowcount` diz se a condição era verdadeira.

Assinatura:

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

Lição: [Transações, constraints e erros de integridade](../../modules/m05/transactions-and-integrity/README.pt-BR.md)

## IntegrityError

Lançada quando uma constraint recusa a mudança. Desfaça a transação com `rollback` e responda 409.

Assinatura:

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

Lição: [Transações, constraints e erros de integridade](../../modules/m05/transactions-and-integrity/README.pt-BR.md)

## selectinload

Carrega os objetos relacionados da lista inteira com uma consulta a mais, em vez de uma consulta por item.

Assinatura:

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

Lição: [Relacionamentos e estratégias de carregamento](../../modules/m05/relationships/README.pt-BR.md)

## from_attributes

Permite que um modelo do Pydantic leia os atributos de um objeto do ORM. Só saem os campos do modelo de saída.

Assinatura:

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

Lição: [De objetos ORM a modelos de resposta](../../modules/m05/orm-to-response-models/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Utilitários de teste](../testing-utilities/README.pt-BR.md) · [Próxima: Opções do uvicorn](../uvicorn-options/README.pt-BR.md)
