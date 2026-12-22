# A Consistent Error Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Define one error format for 404, 409, 422 and 500 and apply it to every route

## Prerequisites

[Custom Exception Handlers](../exception-handlers/README.md), with the environment active and the terminal in the repository folder.

## Concepts

By default, an API has several error formats: a text in `detail`, a list in `detail` for 422 and plain text for 500. The client needs one piece of code for each. A contract fixes a single format.

Problem Details, from RFC 9457, is a ready format: `type`, `title`, `status` and `detail`, with the media type application/problem+json. You can add fields, such as `errors` for validation.

Three handlers cover everything. The one for Starlette's `HTTPException` includes unknown routes and wrong methods; the one for `RequestValidationError` handles the 422; the one for `Exception` handles what nobody expected.

## Examples

The function `problem` is the only place that builds an error:

The example is the file `inventory-service/steps/m04/examples/error_contract.py`:

```python
from http import HTTPStatus

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI(title="Error contract")


class ProblemResponse(JSONResponse):
    media_type = "application/problem+json"


def problem(status: int, detail: str, headers=None, **extra) -> ProblemResponse:
    # Older Python versions still use the previous name of 422.
    title = "Unprocessable Content" if status == 422 else HTTPStatus(status).phrase
    body = {"type": "about:blank", "title": title, "status": status, "detail": detail, **extra}
    return ProblemResponse(body, status_code=status, headers=headers)


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return problem(exc.status_code, str(exc.detail), headers=exc.headers)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    errors = [{"loc": list(error["loc"]), "type": error["type"]} for error in exc.errors()]
    return problem(422, "The request has invalid data.", errors=errors)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, exc: Exception):
    return problem(500, "Unexpected error. Try again later.")


@app.get("/products/{product_id}")
def read_product(product_id: int):
    if product_id == 99:
        raise RuntimeError("database password is wrong")
    if product_id != 1:
        raise HTTPException(404, "Product not found.")
    return {"id": 1, "name": "USB-C cable 1 m"}
```

Run the example in one terminal:

```bash
python -m uvicorn error_contract:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products/1
curl -i http://127.0.0.1:8000/products/2
curl -i http://127.0.0.1:8000/products/abc
curl -i -X DELETE http://127.0.0.1:8000/products/1
curl -i http://127.0.0.1:8000/products/99
curl -i http://127.0.0.1:8000/nowhere
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"id":1,"name":"USB-C cable 1 m"}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"Product not found."}

422 application/problem+json
{"type":"about:blank","title":"Unprocessable Content","status":422,"detail":"The request has invalid data.","errors":[{"loc":["path","product_id"],"type":"int_parsing"}]}

405 application/problem+json
allow: GET
{"type":"about:blank","title":"Method Not Allowed","status":405,"detail":"Method Not Allowed"}

500 application/problem+json
{"type":"about:blank","title":"Internal Server Error","status":500,"detail":"Unexpected error. Try again later."}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"Not Found"}
```

Six situations, one format. In product 99, the real reason stayed in the server terminal, with the traceback, and the client received a neutral text. The 405 kept the `allow` header.

## Common errors

Registering the handler for FastAPI's `HTTPException` instead of Starlette's: unknown routes keep the default format. Forgetting `headers=exc.headers`: Allow and Retry-After disappear. A handler for `Exception` that hides the error without a log: here the server still records the traceback.

## Safety

This validation handler sends only `loc` and `type`. The default one also repeats the received value in `input`, which could be a password.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Bring the function `problem` and the three handlers to your application and make the handler of `InventoryError` use it too. Test 404, 405, 409 and 422, and compare the media type of each.

## Summary

One function builds the errors, a few handlers call it, and the client learns a single format.

## Navigation

[Guide](../../../README.md) · [Previous: Custom Exception Handlers](../exception-handlers/README.md) · [Next: Response Classes and Media Types](../response-classes/README.md)
