# Testando com um banco isolado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Rodar testes em um banco SQLite isolado que é reiniciado entre os testes

## Pré-requisitos

[Sobrescrita de dependências](../dependency-overrides/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um teste com banco precisa de um início conhecido. O jeito mais simples é um banco novo para cada teste. O SQLite em memória é criado em milissegundos e desaparece no fim.

Em memória, cada conexão teria o seu próprio banco. `StaticPool` mantém uma única conexão, dividida entre o teste e a aplicação, e `check_same_thread` permite que o FastAPI a use nas threads dele.

O override de `get_session` dá uma sessão nova a cada requisição, como em produção. O teste olha o resultado com outra sessão, então vê só o que foi realmente salvo.

## Exemplos

A aplicação é parecida com a do módulo M05. Os testes nunca abrem `practice.db`:

O exemplo é o arquivo `inventory-service/steps/m07/examples/test_stock.py`:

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

Execute os testes. Nenhum servidor é necessário. A saída está abaixo do comando; o pytest também mostra o tempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_stock.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

O primeiro teste tirou 2 unidades, e o segundo ainda encontrou 5: cada um recebeu o seu próprio banco. O terceiro confirma que a saída recusada não mudou nada, e o último, que uma saída negativa não é aceita como entrada.

## Erros comuns

O erro "no such table": as tabelas foram criadas em outra conexão; use `StaticPool`. Conferir com a mesma sessão da requisição: ela pode mostrar um objeto que não foi salvo. Dividir um banco entre testes: a ordem passa a importar.

## Segurança

O erro perigoso é um teste que apaga dados de produção. O endereço do banco de teste é fixo na fixture, e nenhum teste lê o endereço da aplicação. O SQLite aceita algumas coisas que outro banco recusa, então execute parte dos testes no mesmo banco que a produção usa.

## Atividade guiada

Trabalhe na pasta `inventory-service/steps/m07/start`. A aplicação está em `main.py` e tem um erro plantado; não o corrija antes que um teste o encontre. Escreva os seus testes em `test_inventory.py`, que já tem o primeiro, e execute-os com este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Crie as fixtures `engine` e `client` para `main.py`. Não use `with TestClient(app)`, porque o lifespan criaria as tabelas no arquivo real. Teste que uma saída é salva e que uma saída recusada não muda nada.

## Resumo

Um banco novo para cada teste, e outra sessão para conferir o que foi salvo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Sobrescrita de dependências](../dependency-overrides/README.pt-BR.md) · [Próxima: Testando autenticação e autorização](../testing-auth/README.pt-BR.md)
