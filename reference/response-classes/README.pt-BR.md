# Classes de resposta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Classes de resposta por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## JSONResponse

Envia JSON com o status e os headers que você escolhe. O conteúdo não é validado pelo `response_model`.

Assinatura:

```text
JSONResponse(content, status_code=..., headers=..., media_type=...)
```

```python
from fastapi.responses import JSONResponse

response = JSONResponse({"status": "busy"}, status_code=503, headers={"Retry-After": "30"})
assert response.body == b'{"status":"busy"}'
assert response.headers["retry-after"] == "30"
```

Lição: [Handlers de exceção personalizados](../../modules/m04/exception-handlers/README.pt-BR.md)

## PlainTextResponse

Envia texto puro em UTF-8, sem as aspas do JSON.

Assinatura:

```text
PlainTextResponse(content)
```

```python
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/motto", response_class=PlainTextResponse)
def motto():
    return "Count twice."


response = TestClient(app).get("/motto")
assert response.text == "Count twice."
assert response.headers["content-type"] == "text/plain; charset=utf-8"
```

Lição: [Classes de resposta e media types](../../modules/m04/response-classes/README.pt-BR.md)

## HTMLResponse

Envia uma página. Escape todo valor que vem de um usuário, ou ele pode executar um script no navegador.

Assinatura:

```text
HTMLResponse(content)
```

```python
from html import escape

from fastapi.responses import HTMLResponse

name = "<script>alert(1)</script>"
response = HTMLResponse(f"<h1>{escape(name)}</h1>")
assert b"<script>" not in response.body
assert response.media_type == "text/html"
```

Lição: [Classes de resposta e media types](../../modules/m04/response-classes/README.pt-BR.md)

## RedirectResponse

Envia o cliente para outro endereço. O padrão, 307, mantém o método. Não redirecione para um endereço dado pelo usuário.

Assinatura:

```text
RedirectResponse(url, status_code=...)
```

```python
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/items")
def old_address():
    return RedirectResponse("/products", status_code=308)


response = TestClient(app).get("/items", follow_redirects=False)
assert (response.status_code, response.headers["location"]) == (308, "/products")
```

Lição: [Classes de resposta e media types](../../modules/m04/response-classes/README.pt-BR.md)

## StreamingResponse

Envia o conteúdo em partes, sem manter tudo na memória. Depois da primeira parte, o status não pode mais mudar.

Assinatura:

```text
StreamingResponse(content, media_type=...)
```

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/export")
def export():
    return StreamingResponse((f"line {n}\n" for n in range(3)), media_type="text/csv")


assert TestClient(app).get("/export").text == "line 0\nline 1\nline 2\n"
```

Lição: [Streaming e respostas grandes](../../modules/m08/streaming-responses/README.pt-BR.md)

## FileResponse

Envia um arquivo do disco. `filename` é o nome do download. Nunca monte o caminho com texto do usuário.

Assinatura:

```text
FileResponse(path, media_type=..., filename=...)
```

```python
import tempfile
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.testclient import TestClient

app = FastAPI()
folder = tempfile.TemporaryDirectory()
report = Path(folder.name) / "report.csv"
report.write_bytes(b"sku\nCBL-001\n")


@app.get("/report")
def read_report():
    return FileResponse(report, media_type="text/csv", filename="stock.csv")


response = TestClient(app).get("/report")
assert response.content == b"sku\nCBL-001\n"
assert response.headers["content-disposition"] == 'attachment; filename="stock.csv"'
folder.cleanup()
```

Lição: [Classes de resposta e media types](../../modules/m04/response-classes/README.pt-BR.md)

## Response

A classe base: envia bytes ou texto como estão. Use-a para uma resposta vazia ou para um media type próprio.

Assinatura:

```text
Response(content=..., status_code=..., headers=..., media_type=...)
```

```python
from fastapi import Response

response = Response(status_code=304, headers={"ETag": '"v1"'})
assert response.body == b""
assert response.headers["etag"] == '"v1"'
```

Lição: [Respostas vazias e condicionais](../../modules/m04/conditional-responses/README.pt-BR.md)

## Your own response class

Uma subclasse dá nome a um media type usado em vários lugares, como o formato de erro da RFC 9457.

Assinatura:

```text
JSONResponse
```

```python
from fastapi.responses import JSONResponse


class ProblemResponse(JSONResponse):
    media_type = "application/problem+json"


response = ProblemResponse({"title": "Conflict", "status": 409}, status_code=409)
assert response.headers["content-type"] == "application/problem+json"
```

Lição: [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Padrões de dependências](../dependency-patterns/README.pt-BR.md) · [Próxima: Status codes e helpers](../status-helpers/README.pt-BR.md)
