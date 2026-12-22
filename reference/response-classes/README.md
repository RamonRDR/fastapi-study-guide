# Response Classes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Response Classes category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## JSONResponse

Sends JSON with a status and headers that you choose. The content is not validated by `response_model`.

Signature:

```text
JSONResponse(content, status_code=..., headers=..., media_type=...)
```

```python
from fastapi.responses import JSONResponse

response = JSONResponse({"status": "busy"}, status_code=503, headers={"Retry-After": "30"})
assert response.body == b'{"status":"busy"}'
assert response.headers["retry-after"] == "30"
```

Lesson: [Custom Exception Handlers](../../modules/m04/exception-handlers/README.md)

## PlainTextResponse

Sends plain text in UTF-8, without the quotes of JSON.

Signature:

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

Lesson: [Response Classes and Media Types](../../modules/m04/response-classes/README.md)

## HTMLResponse

Sends a page. Escape every value that comes from a user, or it can run a script in the browser.

Signature:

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

Lesson: [Response Classes and Media Types](../../modules/m04/response-classes/README.md)

## RedirectResponse

Sends the client to another address. The default 307 keeps the method. Do not redirect to an address given by the user.

Signature:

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

Lesson: [Response Classes and Media Types](../../modules/m04/response-classes/README.md)

## StreamingResponse

Sends the content in parts, without keeping everything in memory. After the first part, the status can no longer change.

Signature:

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

Lesson: [Streaming and Large Responses](../../modules/m08/streaming-responses/README.md)

## FileResponse

Sends a file from the disk. `filename` is the name of the download. Never build the path with text from the user.

Signature:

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

Lesson: [Response Classes and Media Types](../../modules/m04/response-classes/README.md)

## Response

The base class: sends bytes or text as they are. Use it for an empty answer or for your own media type.

Signature:

```text
Response(content=..., status_code=..., headers=..., media_type=...)
```

```python
from fastapi import Response

response = Response(status_code=304, headers={"ETag": '"v1"'})
assert response.body == b""
assert response.headers["etag"] == '"v1"'
```

Lesson: [Empty and Conditional Responses](../../modules/m04/conditional-responses/README.md)

## Your own response class

A subclass gives a name to a media type that is used in many places, such as the error format of RFC 9457.

Signature:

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

Lesson: [A Consistent Error Contract](../../modules/m04/error-contract/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Dependency Patterns](../dependency-patterns/README.md) · [Next: Status Codes and Helpers](../status-helpers/README.md)
