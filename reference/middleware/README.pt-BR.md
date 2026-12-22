# Middleware

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Middleware por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, uma assinatura com as opções mais úteis, um exemplo e a lição que ensina o assunto. Os exemplos são completos: copie um para um arquivo e execute-o. Quando nada é impresso, todo `assert` é verdadeiro. Uma função cujo nome começa com `test_` roda com `python -m pytest`.

## @app.middleware

Executa código em volta de cada requisição. Chame `call_next` uma vez e devolva a resposta.

Assinatura:

```text
middleware("http")
```

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()


@app.middleware("http")
async def add_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


assert TestClient(app).get("/any").headers["x-content-type-options"] == "nosniff"
```

Lição: [Middleware e tempo de requisição](../../modules/m08/middleware/README.pt-BR.md)

## add_middleware

Acrescenta uma classe de middleware com as suas opções. A última acrescentada é a primeira a receber a requisição.

Assinatura:

```text
add_middleware(middleware_class)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
order = []


class Note:
    def __init__(self, app, name):
        self.app, self.name = app, name

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            order.append(self.name)
        await self.app(scope, receive, send)


app.add_middleware(Note, name="first added")
app.add_middleware(Note, name="last added")
TestClient(app).get("/")
assert order == ["last added", "first added"]
```

Lição: [Configuração de CORS](../../modules/m06/cors/README.pt-BR.md)

## CORSMiddleware

Diz ao navegador quais origens podem ler as respostas. Ele não substitui a autenticação.

Assinatura:

```text
CORSMiddleware(app, allow_origins=..., allow_methods=..., allow_headers=..., allow_credentials=...)
```

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["https://shop.example"], allow_methods=["GET"])
client = TestClient(app)
name = "access-control-allow-origin"
assert client.get("/", headers={"Origin": "https://shop.example"}).headers[name] == "https://shop.example"
assert name not in client.get("/", headers={"Origin": "https://other.example"}).headers
```

Lição: [Configuração de CORS](../../modules/m06/cors/README.pt-BR.md)

## GZipMiddleware

Comprime respostas grandes quando o cliente aceita gzip. As pequenas não valem o trabalho.

Assinatura:

```text
GZipMiddleware(app, minimum_size=..., compresslevel=...)
```

```python
from fastapi import FastAPI
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(GZipMiddleware, minimum_size=1000)


@app.get("/text")
def text(size: int):
    return "a" * size


client = TestClient(app)
headers = {"Accept-Encoding": "gzip"}
assert client.get("/text?size=5000", headers=headers).headers["content-encoding"] == "gzip"
assert "content-encoding" not in client.get("/text?size=10", headers=headers).headers
```

Só nesta referência. Lição relacionada: [Middleware e tempo de requisição](../../modules/m08/middleware/README.pt-BR.md)

## TrustedHostMiddleware

Recusa requisições com um header `Host` inesperado, que poderia mudar os links que a API monta.

Assinatura:

```text
TrustedHostMiddleware(app, allowed_hosts=...)
```

```python
from fastapi import FastAPI
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["api.example"])
assert TestClient(app, base_url="http://api.example").get("/docs").status_code == 200
assert TestClient(app, base_url="http://other.example").get("/docs").status_code == 400
```

Só nesta referência. Lição relacionada: [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

## HTTPSRedirectMiddleware

Redireciona HTTP para HTTPS. Quando um proxy já faz isso, deixe com o proxy.

Assinatura:

```text
HTTPSRedirectMiddleware(app)
```

```python
from fastapi import FastAPI
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(HTTPSRedirectMiddleware)
response = TestClient(app, base_url="http://api.example").get("/docs", follow_redirects=False)
assert response.headers["location"] == "https://api.example/docs"
```

Só nesta referência. Lição relacionada: [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções de aplicação e router](../app-and-router-options/README.pt-BR.md) · [Próxima: Utilitários de teste](../testing-utilities/README.pt-BR.md)
