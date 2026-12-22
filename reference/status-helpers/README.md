# Status Codes and Helpers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Status Codes and Helpers category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## Status constants

Names for the status numbers. They are integers, so the name and the number are the same thing.

Signature:

```text
status.HTTP_201_CREATED
```

```python
from fastapi import status

assert status.HTTP_201_CREATED == 201
assert status.HTTP_404_NOT_FOUND == 404
```

Lesson: [Choosing Status Codes](../../modules/m01/status-codes/README.md)

## HTTPStatus

The standard library also has the numbers, with the official phrase of each one.

Signature:

```text
HTTPStatus(value)
```

```python
from http import HTTPStatus

assert HTTPStatus(409).phrase == "Conflict"
assert HTTPStatus.NO_CONTENT == 204
```

Lesson: [A Consistent Error Contract](../../modules/m04/error-contract/README.md)

## status_code in the route

Defines the status of a successful answer and documents it. The default is 200 for all the methods.

Signature:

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

Lesson: [Choosing Status Codes](../../modules/m01/status-codes/README.md)

## response.status_code

Changes the status inside the route, for example when a PUT creates or replaces. The return value is still validated.

Signature:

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

Only in this reference. Related lesson: [Choosing Status Codes](../../modules/m01/status-codes/README.md)

## 204 without a body

Success without a body, common in DELETE. The route returns None and the client must not try to read JSON.

Signature:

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

Lesson: [Empty and Conditional Responses](../../modules/m04/conditional-responses/README.md)

## response.headers

Adds a header to the normal answer of the route, without building a response.

Signature:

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

Lesson: [Response Headers and Location](../../modules/m04/response-headers/README.md)

## response.set_cookie

Sends a cookie. For a session, use `httponly`, `secure` and `samesite`.

Signature:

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

Lesson: [Response Headers and Location](../../modules/m04/response-headers/README.md)

## request.url_for

Builds the address of a route by its name, for example for `Location`. The host comes from the request, so use only the path when you do not trust it.

Signature:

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

Only in this reference. Related lesson: [Response Headers and Location](../../modules/m04/response-headers/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Response Classes](../response-classes/README.md) · [Next: Exceptions and Handlers](../exceptions-and-handlers/README.md)
