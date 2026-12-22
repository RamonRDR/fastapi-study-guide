# How FastAPI Generates OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Trace how routes, models and parameters become the OpenAPI 3.1 document

## Prerequisites

[Workers, Concurrency and Limits](../../m08/workers-and-concurrency/README.md), with the environment active and the terminal in the repository folder.

## Concepts

OpenAPI is a standard document that describes an HTTP API: paths, parameters, bodies, answers and security. FastAPI creates it from your code, in version 3.1, and serves it at `/openapi.json`. The pages `/docs` and `/redoc` only read this document.

Each part has an origin. The decorator gives the path and the method. The function gives the name of the operation and, with its docstring, the description. The types of the parameters and their limits become JSON Schema, and the return type becomes the model of the answer.

Models go to `components/schemas`, and the operations point to them with `$ref`. The document is created at the first use and kept in memory.

## Examples

The route `/explained` shows the main parts of the document that FastAPI created for the other route:

The example is the file `inventory-service/steps/m09/examples/generation.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI(title="OpenAPI generation", version="1.0.0")


class StockOut(BaseModel):
    sku: str
    quantity: int = Field(ge=0, description="Units on the shelf.")


@app.get("/stock/{sku}")
def read_stock(sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")],
               reserve: Annotated[int, Query(ge=0)] = 0) -> StockOut:
    """Units available after the reserve."""
    return StockOut(sku=sku, quantity=max(120 - reserve, 0))


@app.get("/explained", include_in_schema=False)
def explain():
    document = app.openapi()
    operation = document["paths"]["/stock/{sku}"]["get"]
    return {
        "openapi": document["openapi"],
        "paths": list(document["paths"]),
        "operationId": operation["operationId"],
        "description": operation["description"],
        "parameters": operation["parameters"],
        "responses": list(operation["responses"]),
        "response_model": operation["responses"]["200"]["content"]["application/json"]["schema"],
        "StockOut": document["components"]["schemas"]["StockOut"],
    }
```

Run the example in one terminal:

```bash
python -m uvicorn generation:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl "http://127.0.0.1:8000/stock/CBL-001?reserve=20"
curl http://127.0.0.1:8000/explained
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","quantity":100}

200 application/json
{"openapi":"3.1.0","paths":["/stock/{sku}"],"operationId":"read_stock_stock__sku__get","description":"Units available after the reserve.","parameters":[{"name":"sku","in":"path","required":true,"schema":{"type":"string","pattern":"^[A-Z]{3}-[0-9]{3}$","title":"Sku"}},{"name":"reserve","in":"query","required":false,"schema":{"type":"integer","minimum":0,"default":0,"title":"Reserve"}}],"responses":["200","422"],"response_model":{"$ref":"#/components/schemas/StockOut"},"StockOut":{"properties":{"sku":{"type":"string","title":"Sku"},"quantity":{"type":"integer","minimum":0.0,"title":"Quantity","description":"Units on the shelf."}},"type":"object","required":["sku","quantity"],"title":"StockOut"}}
```

The pattern of the SKU, the minimum and the default of `reserve` are in the document without any extra text. The answer 422 was added automatically, because there are parameters to validate. `/explained` does not appear in `paths`, because it uses `include_in_schema=False`.

## Common errors

Writing the document by hand next to the code: the two become different. A route without a return type: the answer appears without a format. Returning a dictionary where there is a model: the document knows nothing about it.

## Safety

The document shows every route, also the ones that people should not know about. `include_in_schema=False` only hides the route from the document: it stays open, and only authentication protects it.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/openapi.json in the browser, with the start application. Find, for GET /products/{sku}, the origin in the code of each part. Then write what a client cannot discover by reading it.

## Summary

The code is the source: types, limits and models become the document.

## Navigation

[Guide](../../../README.md) · [Next: Documenting Operations](../documenting-operations/README.md)
