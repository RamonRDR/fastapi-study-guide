# Utilitários de teste

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Utilitários de teste por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## TestClient

Chama a aplicação sem um servidor. Funciona em funções normais, também para rotas async.

Assinatura:

```text
TestClient(app, base_url=..., raise_server_exceptions=..., headers=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}


response = TestClient(app).get("/health")
assert (response.status_code, response.json()) == (200, {"status": "ok"})
```

Lição: [Testando com TestClient](../../modules/m07/test-client/README.pt-BR.md)

## dependency_overrides

Substitui uma dependência nos testes. A chave é a função original. Limpe o dicionário depois de cada teste.

Assinatura:

```text
app.dependency_overrides[original] = replacement
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def get_user():
    return "real user"


@app.get("/me")
def me(user: Annotated[str, Depends(get_user)]):
    return user


client = TestClient(app)
app.dependency_overrides[get_user] = lambda: "test user"
assert client.get("/me").json() == "test user"
app.dependency_overrides.clear()
assert client.get("/me").json() == "real user"
```

Lição: [Sobrescrita de dependências](../../modules/m07/dependency-overrides/README.pt-BR.md)

## raise_server_exceptions

Por padrão, um erro inesperado aparece no teste. Com `False`, o teste vê o 500 que o cliente receberia.

Assinatura:

```text
TestClient(app, raise_server_exceptions=...)
```

```python
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/fail")
def fail():
    raise RuntimeError("broken")


with pytest.raises(RuntimeError):
    TestClient(app).get("/fail")
assert TestClient(app, raise_server_exceptions=False).get("/fail").status_code == 500
```

Lição: [Testando com TestClient](../../modules/m07/test-client/README.pt-BR.md)

## pytest.fixture

Prepara o que um teste precisa e o entrega pelo nome do parâmetro. O código depois do `yield` faz a limpeza.

Assinatura:

```text
@pytest.fixture
```

```python
import pytest


@pytest.fixture
def stock():
    data = {"CBL-001": 5}
    yield data
    data.clear()


def test_stock(stock):
    assert stock["CBL-001"] == 5
```

Lição: [Fixtures, factories e dados fictícios](../../modules/m07/fixtures-and-factories/README.pt-BR.md)

## pytest.mark.parametrize

Roda o mesmo teste com vários valores. Cada valor aparece como um teste separado no resultado.

Assinatura:

```text
@pytest.mark.parametrize(names, values)
```

```python
import pytest


@pytest.mark.parametrize(("quantity", "valid"), [(0, False), (1, True), (1000, True)])
def test_quantity(quantity, valid):
    assert (0 < quantity <= 1000) == valid
```

Lição: [Fixtures, factories e dados fictícios](../../modules/m07/fixtures-and-factories/README.pt-BR.md)

## pytest.raises

Confere se o código lança uma exceção. O teste falha quando nada é lançado.

Assinatura:

```text
raises(expected_exception, match=...)
```

```python
import pytest


def reserve(available, amount):
    if amount > available:
        raise ValueError("not enough stock")


with pytest.raises(ValueError, match="stock"):
    reserve(available=2, amount=3)
```

Só nesta referência. Lição relacionada: [Uma estratégia de testes para APIs](../../modules/m07/testing-strategy/README.pt-BR.md)

## In-memory database

Cria um banco só para o teste. O StaticPool mantém uma conexão, porque cada conexão nova teria um banco vazio.

Assinatura:

```text
create_engine("sqlite://", poolclass=StaticPool)
```

```python
from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool

engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE product (sku TEXT)"))
with engine.connect() as connection:
    assert connection.execute(text("SELECT count(*) FROM product")).scalar() == 0
engine.dispose()
```

Lição: [Testando com um banco isolado](../../modules/m07/database-tests/README.pt-BR.md)

## monkeypatch

Muda uma variável de ambiente ou um atributo durante um teste e desfaz a mudança no fim.

Assinatura:

```text
monkeypatch.setenv(name, value)
```

```python
import os


def test_page_size(monkeypatch):
    monkeypatch.setenv("INVENTORY_PAGE_SIZE", "50")
    assert os.environ["INVENTORY_PAGE_SIZE"] == "50"
```

Só nesta referência. Lição relacionada: [Fixtures, factories e dados fictícios](../../modules/m07/fixtures-and-factories/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Middleware](../middleware/README.pt-BR.md) · [Próxima: Padrões do SQLAlchemy](../sqlalchemy-patterns/README.pt-BR.md)
