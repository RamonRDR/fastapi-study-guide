# Padrões de dependências

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Padrões de dependências por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## Depends

Chama uma função antes da rota e entrega o resultado à rota. Os parâmetros da função são lidos da requisição.

Assinatura:

```text
Depends(dependency, use_cache=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def page(limit: int = 20, offset: int = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page)]):
    return page


assert TestClient(app).get("/products?offset=40").json() == {"limit": 20, "offset": 40}
```

Lição: [Injeção de dependências com Depends](../../modules/m03/dependency-injection/README.pt-BR.md)

## Annotated alias

Dá um nome a um tipo com a sua dependência, para que as rotas não a repitam.

Assinatura:

```text
Annotated[Type, Depends(function)]
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def get_warehouse() -> str:
    return "main"


Warehouse = Annotated[str, Depends(get_warehouse)]


@app.get("/warehouse")
def read_warehouse(warehouse: Warehouse):
    return warehouse


assert TestClient(app).get("/warehouse").json() == "main"
```

Lição: [Subdependências, cache e aliases com Annotated](../../modules/m03/sub-dependencies/README.pt-BR.md)

## Dependency with yield

Abre um recurso antes da rota e o fecha depois, mesmo quando há um erro. Use `finally` para fechar.

Assinatura:

```text
yield resource
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
events = []


def get_connection():
    events.append("open")
    try:
        yield "connection"
    finally:
        events.append("close")


@app.get("/stock")
def read_stock(connection: Annotated[str, Depends(get_connection)]):
    events.append("route")


TestClient(app).get("/stock")
assert events == ["open", "route", "close"]
```

Lição: [Dependências de classe e dependências com yield](../../modules/m03/class-and-yield-dependencies/README.pt-BR.md)

## Class as a dependency

Cria um objeto da classe para cada requisição. Com os parênteses vazios, o FastAPI usa o tipo do parâmetro.

Assinatura:

```text
Depends()
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


class Page:
    def __init__(self, number: int = 1, size: int = 20):
        self.offset = (number - 1) * size


@app.get("/products")
def list_products(page: Annotated[Page, Depends()]):
    return page.offset


assert TestClient(app).get("/products?number=3").json() == 40
```

Lição: [Dependências de classe e dependências com yield](../../modules/m03/class-and-yield-dependencies/README.pt-BR.md)

## Dependency with settings

Uma função que recebe uma configuração e devolve a dependência. Assim, a mesma regra funciona com valores diferentes.

Assinatura:

```text
Depends(factory(value))
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def require_version(minimum: int):
    def check(x_client_version: Annotated[int, Header()]):
        if x_client_version < minimum:
            raise HTTPException(426, "Update the client.")

    return check


@app.get("/report", dependencies=[Depends(require_version(2))])
def read_report():
    return "ok"


client = TestClient(app)
assert client.get("/report", headers={"X-Client-Version": "2"}).json() == "ok"
assert client.get("/report", headers={"X-Client-Version": "1"}).status_code == 426
```

Lição: [Scopes e autorização por papéis](../../modules/m06/scopes-and-roles/README.pt-BR.md)

## dependencies in the route or router

Executa uma dependência para todas as rotas do router, quando as rotas não precisam do resultado.

Assinatura:

```text
APIRouter(dependencies=[Depends(function)])
```

```python
from fastapi import APIRouter, Depends, FastAPI
from fastapi.testclient import TestClient

calls = []
router = APIRouter(prefix="/stock", dependencies=[Depends(lambda: calls.append("checked"))])


@router.get("")
def read_stock():
    return []


app = FastAPI()
app.include_router(router)
assert TestClient(app).get("/stock").json() == []
assert calls == ["checked"]
```

Lição: [Organizando com APIRouter](../../modules/m03/routers/README.pt-BR.md)

## Cache of the dependency

Em uma requisição, a mesma dependência roda só uma vez, mesmo usada em vários lugares. `use_cache=False` a executa todas as vezes.

Assinatura:

```text
Depends(dependency, use_cache=False)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
calls = []


def number():
    calls.append(1)
    return len(calls)


@app.get("/cached")
def cached(a: Annotated[int, Depends(number)], b: Annotated[int, Depends(number)]):
    return [a, b]


@app.get("/fresh")
def fresh(a: Annotated[int, Depends(number)], b: Annotated[int, Depends(number, use_cache=False)]):
    return [a, b]


client = TestClient(app)
assert client.get("/cached").json() == [1, 1]
assert client.get("/fresh").json() == [2, 3]
```

Lição: [Subdependências, cache e aliases com Annotated](../../modules/m03/sub-dependencies/README.pt-BR.md)

## Settings with lru_cache

Lê as configurações uma vez e compartilha o objeto. Nos testes, limpe o cache ou substitua a dependência.

Assinatura:

```text
lru_cache
```

```python
import os
from functools import lru_cache


@lru_cache
def get_settings():
    return {"page_size": int(os.environ.get("INVENTORY_PAGE_SIZE", "20"))}


assert get_settings() is get_settings()
get_settings.cache_clear()
```

Lição: [Configurações e variáveis de ambiente](../../modules/m03/settings/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções de campos do Pydantic](../pydantic-field-options/README.pt-BR.md) · [Próxima: Classes de resposta](../response-classes/README.pt-BR.md)
