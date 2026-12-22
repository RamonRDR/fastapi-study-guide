# Status codes e helpers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Status codes e helpers por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## Status constants

Nomes para os números de status. São inteiros, então o nome e o número são a mesma coisa.

Assinatura:

```text
status.HTTP_201_CREATED
```

```python
from fastapi import status

assert status.HTTP_201_CREATED == 201
assert status.HTTP_404_NOT_FOUND == 404
```

Lição: [Escolhendo status codes](../../modules/m01/status-codes/README.pt-BR.md)

## HTTPStatus

A biblioteca padrão também tem os números, com a frase oficial de cada um.

Assinatura:

```text
HTTPStatus(value)
```

```python
from http import HTTPStatus

assert HTTPStatus(409).phrase == "Conflict"
assert HTTPStatus.NO_CONTENT == 204
```

Lição: [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)

## status_code in the route

Define o status de uma resposta de sucesso e o documenta. O padrão é 200 para todos os métodos.

Assinatura:

```text
post(path, status_code=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/products", status_code=201)
def create_product():
    return {"sku": "CBL-001"}


assert TestClient(app).post("/products").status_code == 201
```

Lição: [Escolhendo status codes](../../modules/m01/status-codes/README.pt-BR.md)

## response.status_code

Muda o status dentro da rota, por exemplo quando um PUT cria ou substitui. O valor devolvido ainda é validado.

Assinatura:

```text
Response
```

```python
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient

app = FastAPI()
stock = {}


@app.put("/stock/{sku}")
def put_stock(sku: str, quantity: int, response: Response):
    response.status_code = 200 if sku in stock else 201
    stock[sku] = quantity
    return stock


client = TestClient(app)
assert client.put("/stock/CBL-001?quantity=1").status_code == 201
assert client.put("/stock/CBL-001?quantity=2").status_code == 200
```

Só nesta referência. Lição relacionada: [Escolhendo status codes](../../modules/m01/status-codes/README.pt-BR.md)

## 204 without a body

Sucesso sem corpo, comum no DELETE. A rota devolve None, e o cliente não deve tentar ler JSON.

Assinatura:

```text
delete(path, status_code=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.delete("/products/{sku}", status_code=204)
def delete_product(sku: str) -> None:
    pass


response = TestClient(app).delete("/products/CBL-001")
assert (response.status_code, response.content) == (204, b"")
```

Lição: [Respostas vazias e condicionais](../../modules/m04/conditional-responses/README.pt-BR.md)

## response.headers

Acrescenta um header à resposta normal da rota, sem montar uma resposta.

Assinatura:

```text
Response
```

```python
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products")
def list_products(response: Response):
    response.headers["Cache-Control"] = "max-age=60"
    return []


assert TestClient(app).get("/products").headers["cache-control"] == "max-age=60"
```

Lição: [Headers de resposta e Location](../../modules/m04/response-headers/README.pt-BR.md)

## response.set_cookie

Envia um cookie. Para uma sessão, use `httponly`, `secure` e `samesite`.

Assinatura:

```text
set_cookie(key, value, max_age=..., httponly=..., secure=..., samesite=...)
```

```python
from fastapi import Response

response = Response()
response.set_cookie("theme", "dark", max_age=3600, httponly=True, secure=True, samesite="lax")
cookie = response.headers["set-cookie"]
assert cookie.startswith("theme=dark")
assert "HttpOnly" in cookie and "Secure" in cookie
```

Lição: [Headers de resposta e Location](../../modules/m04/response-headers/README.pt-BR.md)

## request.url_for

Monta o endereço de uma rota pelo nome, por exemplo para o `Location`. O host vem da requisição, então use só o caminho quando não confiar nele.

Assinatura:

```text
url_for(name)
```

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products/{sku}")
def read_product(sku: str, request: Request):
    return request.url_for("read_product", sku=sku).path


assert TestClient(app).get("/products/CBL-001").json() == "/products/CBL-001"
```

Só nesta referência. Lição relacionada: [Headers de resposta e Location](../../modules/m04/response-headers/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Classes de resposta](../response-classes/README.pt-BR.md) · [Próxima: Exceções e handlers](../exceptions-and-handlers/README.pt-BR.md)
