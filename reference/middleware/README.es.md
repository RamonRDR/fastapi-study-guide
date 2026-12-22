# Middleware

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Middleware por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## @app.middleware

Ejecuta código alrededor de cada solicitud. Llama a `call_next` una vez y devuelve la respuesta.

Firma:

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

Lección: [Middleware y tiempo de solicitud](../../modules/m08/middleware/README.es.md)

## add_middleware

Añade una clase de middleware con sus opciones. La última añadida es la primera en recibir la solicitud.

Firma:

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

Lección: [Configuración de CORS](../../modules/m06/cors/README.es.md)

## CORSMiddleware

Indica al navegador qué orígenes pueden leer las respuestas. No sustituye a la autenticación.

Firma:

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

Lección: [Configuración de CORS](../../modules/m06/cors/README.es.md)

## GZipMiddleware

Comprime respuestas grandes cuando el cliente acepta gzip. Las pequeñas no merecen el trabajo.

Firma:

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

Solo en esta referencia. Lección relacionada: [Middleware y tiempo de solicitud](../../modules/m08/middleware/README.es.md)

## TrustedHostMiddleware

Rechaza solicitudes con un header `Host` inesperado, que podría cambiar los enlaces que construye la API.

Firma:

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

Solo en esta referencia. Lección relacionada: [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

## HTTPSRedirectMiddleware

Redirige HTTP a HTTPS. Cuando un proxy ya lo hace, déjaselo al proxy.

Firma:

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

Solo en esta referencia. Lección relacionada: [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de aplicación y router](../app-and-router-options/README.es.md) · [Siguiente: Utilidades de prueba](../testing-utilities/README.es.md)
