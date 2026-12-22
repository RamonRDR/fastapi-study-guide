# Opções de aplicação e router

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Opções de aplicação e router por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## title, version, summary

Descreve a API no documento. `version` é a versão da sua API, não do OpenAPI.

Assinatura:

```text
FastAPI(title=..., version=..., summary=..., description=...)
```

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory", version="1.4.0", summary="Stock of a fictional store.")
assert app.openapi()["info"] == {"title": "Inventory", "summary": "Stock of a fictional store.", "version": "1.4.0"}
```

Lição: [Personalizando o documento OpenAPI](../../modules/m09/customizing-openapi/README.pt-BR.md)

## lifespan

Executa código antes da primeira requisição e depois da última. Nos testes, ele só roda dentro de `with TestClient(app)`.

Assinatura:

```text
FastAPI(lifespan=...)
```

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.testclient import TestClient

events = []


@asynccontextmanager
async def lifespan(app: FastAPI):
    events.append("start")
    yield
    events.append("stop")


with TestClient(FastAPI(lifespan=lifespan)):
    assert events == ["start"]
assert events == ["start", "stop"]
```

Lição: [Lifespan: inicialização e encerramento](../../modules/m03/lifespan/README.pt-BR.md)

## docs_url, redoc_url, openapi_url

Muda ou desliga as páginas de documentação. Escondê-las não protege as rotas.

Assinatura:

```text
FastAPI(docs_url=..., redoc_url=..., openapi_url=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

client = TestClient(FastAPI(docs_url="/help", redoc_url=None))
assert client.get("/help").status_code == 200
assert client.get("/docs").status_code == 404
assert client.get("/redoc").status_code == 404
```

Só nesta referência. Lição relacionada: [Documentação interativa: Swagger UI e ReDoc](../../modules/m00/interactive-docs/README.pt-BR.md)

## APIRouter

Agrupa rotas em outro arquivo. O prefixo começa com uma barra e não termina com uma.

Assinatura:

```text
APIRouter(prefix=..., tags=..., dependencies=..., responses=..., deprecated=...)
```

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/{sku}")
def read_product(sku: str):
    return sku


app = FastAPI()
app.include_router(router)
assert TestClient(app).get("/products/CBL-001").json() == "CBL-001"
```

Lição: [Organizando com APIRouter](../../modules/m03/routers/README.pt-BR.md)

## include_router

Acrescenta as rotas do router à aplicação. Outro prefixo aqui é útil para versões.

Assinatura:

```text
include_router(router, prefix=..., tags=..., dependencies=...)
```

```python
from fastapi import APIRouter, FastAPI

router = APIRouter()


@router.get("/products")
def list_products():
    return []


app = FastAPI()
app.include_router(router, prefix="/v1")
app.include_router(router, prefix="/v2")
assert list(app.openapi()["paths"]) == ["/v1/products", "/v2/products"]
```

Lição: [Estratégias de versionamento de API](../../modules/m09/versioning-strategies/README.pt-BR.md)

## response_model

Valida, filtra e documenta a resposta. O tipo de retorno faz o mesmo; use a opção quando os tipos forem diferentes.

Assinatura:

```text
get(path, response_model=..., response_model_exclude_unset=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class ProductOut(BaseModel):
    sku: str


@app.get("/product", response_model=ProductOut)
def read_product():
    return {"sku": "CBL-001", "cost_cents": 700}


assert TestClient(app).get("/product").json() == {"sku": "CBL-001"}
```

Lição: [Filtrando a saída com response_model](../../modules/m02/response-model/README.pt-BR.md)

## summary, description, tags

Descreve a operação. Sem eles, o FastAPI usa o nome e a docstring da função.

Assinatura:

```text
get(path, summary=..., description=..., tags=..., operation_id=...)
```

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/stock", tags=["stock"])
def read_stock():
    """Units of each product."""


operation = app.openapi()["paths"]["/stock"]["get"]
assert (operation["summary"], operation["description"]) == ("Read Stock", "Units of each product.")
```

Lição: [Documentando operações](../../modules/m09/documenting-operations/README.pt-BR.md)

## deprecated

Marca a operação no documento. Ela ainda funciona: anuncie o fim também nos headers.

Assinatura:

```text
get(path, deprecated=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/old", deprecated=True)
def old():
    return "still works"


assert app.openapi()["paths"]["/old"]["get"]["deprecated"] is True
assert TestClient(app).get("/old").json() == "still works"
```

Lição: [Depreciação e sunset](../../modules/m09/deprecation/README.pt-BR.md)

## include_in_schema

Deixa uma rota fora do documento. Quem conhece o endereço ainda pode chamá-la.

Assinatura:

```text
get(path, include_in_schema=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/internal", include_in_schema=False)
def internal():
    return "visible to anyone"


assert app.openapi()["paths"] == {}
assert TestClient(app).get("/internal").status_code == 200
```

Lição: [Como o FastAPI gera o OpenAPI](../../modules/m09/openapi-generation/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Utilitários de segurança](../security-utilities/README.pt-BR.md) · [Próxima: Middleware](../middleware/README.pt-BR.md)
