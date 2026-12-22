# Middleware

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Middleware category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## @app.middleware

Runs code around every request. Call `call_next` once and return the response.

Signature:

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

Lesson: [Middleware and Request Timing](../../modules/m08/middleware/README.md)

## add_middleware

Adds a middleware class with its options. The last one added is the first to receive the request.

Signature:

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

Lesson: [CORS Configuration](../../modules/m06/cors/README.md)

## CORSMiddleware

Tells the browser which origins may read the answers. It does not replace authentication.

Signature:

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

Lesson: [CORS Configuration](../../modules/m06/cors/README.md)

## GZipMiddleware

Compresses large answers when the client accepts gzip. Small ones are not worth the work.

Signature:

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

Only in this reference. Related lesson: [Middleware and Request Timing](../../modules/m08/middleware/README.md)

## TrustedHostMiddleware

Refuses requests with an unexpected `Host` header, which could change the links that the API builds.

Signature:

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

Only in this reference. Related lesson: [Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md)

## HTTPSRedirectMiddleware

Redirects HTTP to HTTPS. When a proxy already does this, leave it to the proxy.

Signature:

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

Only in this reference. Related lesson: [Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Application and Router Options](../app-and-router-options/README.md) · [Next: Testing Utilities](../testing-utilities/README.md)
