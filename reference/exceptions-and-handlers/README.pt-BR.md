# Exceções e handlers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Exceções e handlers por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## HTTPException

Interrompe a rota e envia um erro. Use `raise`, não `return`. `detail` pode ser qualquer valor JSON.

Assinatura:

```text
HTTPException(status_code, detail=..., headers=...)
```

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products/{sku}")
def read_product(sku: str):
    raise HTTPException(404, "Product not found.")


response = TestClient(app).get("/products/XXX-999")
assert (response.status_code, response.json()) == (404, {"detail": "Product not found."})
```

Lição: [Lançando HTTPException](../../modules/m04/http-exception/README.pt-BR.md)

## HTTPException with headers

Alguns erros precisam de um header: `WWW-Authenticate` no 401, `Retry-After` no 429 e no 503.

Assinatura:

```text
HTTPException(status_code, headers=...)
```

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/busy")
def busy():
    raise HTTPException(503, "Try again later.", headers={"Retry-After": "30"})


assert TestClient(app).get("/busy").headers["retry-after"] == "30"
```

Lição: [A dependência do usuário atual](../../modules/m06/current-user/README.pt-BR.md)

## exception_handler

Converte uma exceção do seu código em uma resposta, para que as regras de negócio não conheçam o HTTP.

Assinatura:

```text
exception_handler(exc_class_or_status_code)
```

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()


class NotEnoughStock(Exception):
    pass


@app.exception_handler(NotEnoughStock)
async def not_enough_stock(request: Request, exc: NotEnoughStock):
    return JSONResponse({"detail": "There is not enough stock."}, status_code=409)


@app.post("/exits")
def register_exit():
    raise NotEnoughStock


assert TestClient(app).post("/exits").status_code == 409
```

Lição: [Handlers de exceção personalizados](../../modules/m04/exception-handlers/README.pt-BR.md)

## RequestValidationError

Lançada quando a requisição é inválida. Um handler para ela muda o formato do 422. Não repita o valor recusado na resposta.

Assinatura:

```text
RequestValidationError(errors)
```

```python
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.exception_handler(RequestValidationError)
async def invalid(request: Request, exc: RequestValidationError):
    return JSONResponse([error["loc"][-1] for error in exc.errors()], status_code=422)


@app.get("/products")
def list_products(limit: int):
    return []


assert TestClient(app).get("/products?limit=x").json() == ["limit"]
```

Lição: [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)

## HTTPException of Starlette

Registre o handler para esta classe para também pegar o 404 de um endereço desconhecido e o 405, que não são lançados pelo FastAPI.

Assinatura:

```text
HTTPException(status_code, detail=...)
```

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from starlette.exceptions import HTTPException

app = FastAPI()


@app.exception_handler(HTTPException)
async def http_error(request: Request, exc: HTTPException):
    return JSONResponse({"error": exc.status_code}, status_code=exc.status_code, headers=exc.headers)


assert TestClient(app).get("/unknown").json() == {"error": 404}
```

Lição: [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)

## Handler for Exception

Dá ao último 500 um texto seguro. A exceção ainda chega ao servidor, que a registra no log.

Assinatura:

```text
exception_handler(Exception)
```

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.exception_handler(Exception)
async def unexpected(request: Request, exc: Exception):
    return JSONResponse({"detail": "Unexpected error."}, status_code=500)


@app.get("/fail")
def fail():
    raise RuntimeError("private detail")


response = TestClient(app, raise_server_exceptions=False).get("/fail")
assert response.json() == {"detail": "Unexpected error."}
```

Lição: [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)

## responses

Documenta os erros da operação. Ela não os envia: a rota ainda precisa lançar o erro.

Assinatura:

```text
get(path, responses=...)
```

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/products/{sku}", responses={404: {"description": "Product not found."}})
def read_product(sku: str):
    return sku


responses = app.openapi()["paths"]["/products/{sku}"]["get"]["responses"]
assert list(responses) == ["200", "404", "422"]
```

Lição: [Documentando operações](../../modules/m09/documenting-operations/README.pt-BR.md)

## ResponseValidationError

Lançada quando a rota devolve dados que não combinam com o modelo de resposta. É um erro do servidor, então o cliente recebe 500.

Assinatura:

```text
ResponseValidationError(errors)
```

```python
import pytest
from fastapi import FastAPI
from fastapi.exceptions import ResponseValidationError
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/count")
def count() -> int:
    return "many"


with pytest.raises(ResponseValidationError):
    TestClient(app).get("/count")
assert TestClient(app, raise_server_exceptions=False).get("/count").status_code == 500
```

Lição: [Filtrando a saída com response_model](../../modules/m02/response-model/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Status codes e helpers](../status-helpers/README.pt-BR.md) · [Próxima: Utilitários de segurança](../security-utilities/README.pt-BR.md)
