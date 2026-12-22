# Raising HTTPException

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Raise HTTPException with the right status, detail and headers

## Prerequisites

[Separating Routes, Services and Repositories](../../m03/service-layer/README.md), with the environment active and the terminal in the repository folder.

## Concepts

`HTTPException` ends the request with a status and an explanation. It is raised, not returned: the code after it does not run, at any depth of functions.

The second argument, `detail`, goes to the body. It can be a text or a structure such as a dictionary, useful when the client's program has to react to a code.

Some statuses ask for a header. 503 and 429 can say when to try again, with `Retry-After`; 401 says how to authenticate, with `WWW-Authenticate`. The `headers` argument adds them.

## Examples

Three failures: something that does not exist, a conflict with the current state and a temporary problem:

The example is the file `inventory-service/steps/m04/examples/http_exception.py`:

```python
from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="HTTPException")
products = {"CBL-001": 0}


@app.get("/products/{sku}")
def read_product(sku: str):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return {"sku": sku, "quantity": products[sku]}


@app.post("/products/{sku}/reservations", status_code=status.HTTP_201_CREATED)
def reserve(sku: str):
    if products.get(sku, 0) == 0:
        raise HTTPException(status.HTTP_409_CONFLICT, {"code": "out_of_stock", "sku": sku})
    return {"reserved": sku}


@app.get("/reports")
def read_report():
    raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "The report is being prepared.",
                        headers={"Retry-After": "30"})
```

Run the example in one terminal:

```bash
python -m uvicorn http_exception:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/products/ZZZ-999
curl -i -X POST http://127.0.0.1:8000/products/CBL-001/reservations
curl -i http://127.0.0.1:8000/reports
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
404 application/json
{"detail":"Product not found."}

409 application/json
{"detail":{"code":"out_of_stock","sku":"CBL-001"}}

503 application/json
retry-after: 30
{"detail":"The report is being prepared."}
```

404 for a missing product, 409 because the reservation conflicts with a stock of zero, and 503 with the header that suggests waiting 30 seconds.

## Common errors

Writing `return HTTPException(...)`: the client receives 200 or an internal error, so use `raise`. A wide `except Exception` around the route: it also catches your HTTPException. A 400 for everything: the client cannot tell what to do.

## Safety

Say what happened, not how the inside works. When even the existence of a resource is private, answer 404 instead of 403.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Check that the application answers:

```bash
curl http://127.0.0.1:8000/health
```

Request a product that does not exist and see the 500. Make GET /products/{sku} answer 404 and POST /products answer 409 for a repeated SKU, both with `HTTPException`.

## Summary

`raise HTTPException` with the status that tells the client what to do, a clear `detail` and, when it helps, headers.

## Navigation

[Guide](../../../README.md) · [Next: Custom Exception Handlers](../exception-handlers/README.md)
