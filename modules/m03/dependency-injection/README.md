# Dependency Injection with Depends

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Declare dependencies with Depends and explain how FastAPI resolves them for each request

## Prerequisites

[Partial Updates with PATCH](../../m02/partial-updates/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A dependency is a function that prepares something a route needs: options, a connection, the current user. The route declares it with `Depends`, and FastAPI calls it.

On each request, FastAPI looks at the arguments of the dependency as if they were arguments of the route, reads and validates them, calls the function and delivers the result. Then it runs the route.

The gain is that the rule stays in one place. A route says what it needs, not how to build it, and in tests you can swap the dependency for another.

## Examples

Two routes share the same paging options:

The example is the file `inventory-service/steps/m03/examples/dependency_injection.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Query

app = FastAPI(title="Dependency injection")


def page_options(limit: Annotated[int, Query(ge=1, le=50)] = 10, offset: Annotated[int, Query(ge=0)] = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "products", "page": page}


@app.get("/orders")
def list_orders(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "orders", "page": page}
```

Run the example in one terminal:

```bash
python -m uvicorn dependency_injection:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/orders?limit=5&offset=20"
curl -i "http://127.0.0.1:8000/orders?limit=0"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"resource":"products","page":{"limit":10,"offset":0}}

200 application/json
{"resource":"orders","page":{"limit":5,"offset":20}}

422 application/json
{"detail":[{"type":"greater_than_equal","loc":["query","limit"],"msg":"Input should be greater than or equal to 1","input":"0","ctx":{"ge":1}}]}
```

The limits are valid for both routes, and the error points to `limit` in the query, as if the parameter belonged to the route itself. In /docs, both operations show the two parameters.

## Common errors

Writing `Depends(page_options())`, with parentheses: that calls the function when the file is loaded, so pass only the name. Calling the dependency by hand inside the route: the validation is lost. Using `Depends` for a simple calculation that does not depend on the request: an ordinary function is enough.

## Safety

Access checks are good dependencies, because one shared rule is hard to forget halfway. But a dependency protects only the routes that declare it.

## Guided activity

Work in the file `inventory-service/steps/m03/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Check that the application answers:

```bash
curl http://127.0.0.1:8000/health
```

Move `limit` and `offset` from GET /products to a function `page_options` and receive the result with `Depends`. The behavior must stay the same, including the 422 for `limit=0`.

## Summary

Declare what the route needs with `Depends`, and FastAPI resolves it on every request, with validation and documentation.

## Navigation

[Guide](../../../README.md) · [Next: Class Dependencies and Dependencies with yield](../class-and-yield-dependencies/README.md)
