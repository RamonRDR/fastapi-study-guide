# Exceptions and Handlers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Exceptions and Handlers category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## HTTPException

Stops the route and sends an error. Use `raise`, not `return`. `detail` can be any JSON value.

Signature:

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

Lesson: [Raising HTTPException](../../modules/m04/http-exception/README.md)

## HTTPException with headers

Some errors need a header: `WWW-Authenticate` in 401, `Retry-After` in 429 and 503.

Signature:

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

Lesson: [The Current User Dependency](../../modules/m06/current-user/README.md)

## exception_handler

Converts an exception of your code into an answer, so that the business rules do not know HTTP.

Signature:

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

Lesson: [Custom Exception Handlers](../../modules/m04/exception-handlers/README.md)

## RequestValidationError

Raised when the request is invalid. A handler for it changes the format of 422. Do not repeat the refused value in the answer.

Signature:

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

Lesson: [A Consistent Error Contract](../../modules/m04/error-contract/README.md)

## HTTPException of Starlette

Register the handler for this class to also catch the 404 of an unknown address and the 405, which FastAPI does not raise.

Signature:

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

Lesson: [A Consistent Error Contract](../../modules/m04/error-contract/README.md)

## Handler for Exception

Gives the last 500 a safe text. The exception still reaches the server, which records it in the log.

Signature:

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

Lesson: [A Consistent Error Contract](../../modules/m04/error-contract/README.md)

## responses

Documents the errors of the operation. It does not send them: the route still needs to raise the error.

Signature:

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

Lesson: [Documenting Operations](../../modules/m09/documenting-operations/README.md)

## ResponseValidationError

Raised when the route returns data that does not match the response model. It is an error of the server, so the client receives 500.

Signature:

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

Lesson: [Filtering Output with response_model](../../modules/m02/response-model/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Status Codes and Helpers](../status-helpers/README.md) · [Next: Security Utilities](../security-utilities/README.md)
