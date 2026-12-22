# Parâmetros de path operations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Parâmetros de path operations por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## Path

Valida um valor que vem no caminho. Um path parameter é sempre obrigatório, então não tem valor padrão.

Assinatura:

```text
Path(title=..., ge=..., le=..., pattern=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Path
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/shelves/{number}")
def read_shelf(number: Annotated[int, Path(ge=1, le=40)]):
    return {"shelf": number}


client = TestClient(app)
assert client.get("/shelves/7").json() == {"shelf": 7}
assert client.get("/shelves/41").status_code == 422
```

Lição: [Validando parâmetros com Path e Query](../../modules/m01/parameter-validation/README.pt-BR.md)

## Query

Valida um valor da query string. Com um valor padrão, o parâmetro é opcional.

Assinatura:

```text
Query(alias=..., ge=..., le=..., max_length=..., deprecated=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products")
def list_products(limit: Annotated[int, Query(ge=1, le=100)] = 20):
    return {"limit": limit}


client = TestClient(app)
assert client.get("/products").json() == {"limit": 20}
assert client.get("/products?limit=0").status_code == 422
```

Lição: [Parâmetros de query, valores padrão e opcionais](../../modules/m01/query-parameters/README.pt-BR.md)

## Query with a list

Recebe um parâmetro repetido no endereço. Sem Query, o FastAPI espera a lista no corpo.

Assinatura:

```text
Query()
```

```python
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products")
def list_products(tag: Annotated[list[str], Query()] = []):
    return tag


assert TestClient(app).get("/products?tag=usb&tag=cable").json() == ["usb", "cable"]
```

Lição: [Validando parâmetros com Path e Query](../../modules/m01/parameter-validation/README.pt-BR.md)

## Query with a model

Agrupa os query parameters em um modelo do Pydantic. Com `extra="forbid"`, um parâmetro desconhecido é recusado.

Assinatura:

```text
Query()
```

```python
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Filters(BaseModel):
    model_config = {"extra": "forbid"}
    limit: int = 20
    low_stock: bool = False


@app.get("/products")
def list_products(filters: Annotated[Filters, Query()]):
    return filters


client = TestClient(app)
assert client.get("/products?low_stock=true").json() == {"limit": 20, "low_stock": True}
assert client.get("/products?colour=red").status_code == 422
```

Só nesta referência. Lição relacionada: [Modelos do Pydantic v2](../../modules/m02/pydantic-basics/README.pt-BR.md)

## Body

Lê um só valor do corpo JSON. Um modelo do Pydantic não precisa de Body. Com `embed=True`, o valor vem dentro de uma chave.

Assinatura:

```text
Body(embed=..., examples=..., media_type=...)
```

```python
from typing import Annotated

from fastapi import Body, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.put("/stock/{sku}")
def change_stock(sku: str, quantity: Annotated[int, Body(ge=0, embed=True)]):
    return {sku: quantity}


assert TestClient(app).put("/stock/CBL-001", json={"quantity": 5}).json() == {"CBL-001": 5}
```

Lição: [Recebendo um corpo de requisição](../../modules/m01/request-body-basics/README.pt-BR.md)

## Header

Lê um header da requisição. Os sublinhados do nome viram hífens: `x_request_id` lê `X-Request-ID`.

Assinatura:

```text
Header(alias=..., convert_underscores=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Header
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/echo")
def echo(x_request_id: Annotated[str | None, Header()] = None):
    return x_request_id


assert TestClient(app).get("/echo", headers={"X-Request-ID": "abc"}).json() == "abc"
```

Lição: [Lendo headers e cookies](../../modules/m01/headers-and-cookies/README.pt-BR.md)

## Cookie

Lê um cookie da requisição. Qualquer pessoa pode mudar um cookie, então valide-o como qualquer outra entrada.

Assinatura:

```text
Cookie(alias=...)
```

```python
from typing import Annotated, Literal

from fastapi import Cookie, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/theme")
def read_theme(theme: Annotated[Literal["light", "dark"], Cookie()] = "light"):
    return theme


assert TestClient(app).get("/theme").json() == "light"
assert TestClient(app, cookies={"theme": "dark"}).get("/theme").json() == "dark"
```

Lição: [Lendo headers e cookies](../../modules/m01/headers-and-cookies/README.pt-BR.md)

## Form

Lê um campo de formulário em vez de JSON. Precisa do pacote python-multipart.

Assinatura:

```text
Form(min_length=..., max_length=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Form
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/contact")
def contact(message: Annotated[str, Form(max_length=200)]):
    return {"received": message}


client = TestClient(app)
assert client.post("/contact", data={"message": "Hello"}).json() == {"received": "Hello"}
assert client.post("/contact", json={"message": "Hello"}).status_code == 422
```

Lição: [O fluxo OAuth2 password](../../modules/m06/oauth2-password-flow/README.pt-BR.md)

## UploadFile

Recebe um arquivo enviado em um formulário, sem manter um arquivo grande na memória. O nome e o tipo vêm do cliente: não confie neles.

Assinatura:

```text
UploadFile
```

```python
from fastapi import FastAPI, UploadFile
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/imports")
def import_products(file: UploadFile):
    return {"name": file.filename, "lines": len(file.file.read().splitlines())}


files = {"file": ("products.csv", b"sku\nCBL-001\n", "text/csv")}
assert TestClient(app).post("/imports", files=files).json() == {"name": "products.csv", "lines": 2}
```

Só nesta referência. Lição relacionada: [Recebendo um corpo de requisição](../../modules/m01/request-body-basics/README.pt-BR.md)

## Request

Dá acesso direto à requisição, para o que os outros parâmetros não cobrem. O que você lê dela não é validado nem documentado.

Assinatura:

```text
Request
```

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/where")
def where(request: Request):
    return [request.method, request.url.path]


assert TestClient(app).get("/where").json() == ["GET", "/where"]
```

Lição: [Lendo headers e cookies](../../modules/m01/headers-and-cookies/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próxima: Opções de campos do Pydantic](../pydantic-field-options/README.pt-BR.md)
