# Clases de respuesta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Clases de respuesta por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## JSONResponse

Envía JSON con el estado y los headers que eliges. El contenido no lo valida `response_model`.

Firma:

```text
JSONResponse(content, status_code=..., headers=..., media_type=...)
```

```python
from fastapi.responses import JSONResponse

response = JSONResponse({"status": "busy"}, status_code=503, headers={"Retry-After": "30"})
assert response.body == b'{"status":"busy"}'
assert response.headers["retry-after"] == "30"
```

Lección: [Manejadores de excepciones personalizados](../../modules/m04/exception-handlers/README.es.md)

## PlainTextResponse

Envía texto plano en UTF-8, sin las comillas de JSON.

Firma:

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

Lección: [Clases de respuesta y media types](../../modules/m04/response-classes/README.es.md)

## HTMLResponse

Envía una página. Escapa todo valor que viene de un usuario, o puede ejecutar un script en el navegador.

Firma:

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

Lección: [Clases de respuesta y media types](../../modules/m04/response-classes/README.es.md)

## RedirectResponse

Envía al cliente a otra dirección. El valor predeterminado, 307, mantiene el método. No redirijas a una dirección dada por el usuario.

Firma:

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

Lección: [Clases de respuesta y media types](../../modules/m04/response-classes/README.es.md)

## StreamingResponse

Envía el contenido por partes, sin mantener todo en memoria. Después de la primera parte, el estado ya no puede cambiar.

Firma:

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

Lección: [Streaming y respuestas grandes](../../modules/m08/streaming-responses/README.es.md)

## FileResponse

Envía un archivo del disco. `filename` es el nombre de la descarga. Nunca construyas la ruta con texto del usuario.

Firma:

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

Lección: [Clases de respuesta y media types](../../modules/m04/response-classes/README.es.md)

## Response

La clase base: envía bytes o texto tal como están. Úsala para una respuesta vacía o para un media type propio.

Firma:

```text
Response(content=..., status_code=..., headers=..., media_type=...)
```

```python
from fastapi import Response

response = Response(status_code=304, headers={"ETag": '"v1"'})
assert response.body == b""
assert response.headers["etag"] == '"v1"'
```

Lección: [Respuestas vacías y condicionales](../../modules/m04/conditional-responses/README.es.md)

## Your own response class

Una subclase da nombre a un media type usado en varios lugares, como el formato de error de la RFC 9457.

Firma:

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

Lección: [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Patrones de dependencias](../dependency-patterns/README.es.md) · [Siguiente: Códigos de estado y helpers](../status-helpers/README.es.md)
