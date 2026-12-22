# Filtering Output with response_model

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use response_model and return type annotations to filter and document responses

## Prerequisites

[Separate Input and Output Models](../input-output-models/README.md), with the environment active and the terminal in the repository folder.

## Concepts

`response_model` in the decorator says what the answer looks like. FastAPI validates what the function returned, keeps only the declared fields and uses the model in the documentation.

If the function already returns an instance of that model, the return annotation, such as `-> ProductRead`, does the same job. Use `response_model` when the function returns something else, such as a dictionary or a database object.

`response_model_exclude_none` removes fields with null. It makes the answer smaller, but the client then has to deal with fields that are sometimes missing.

## Examples

The same row, returned raw, filtered, without nulls and with a broken contract:

The example is the file `inventory-service/steps/m02/examples/response_model.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Response model")
row = {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290, "supplier_cost_cents": 700}


class ProductRead(BaseModel):
    sku: str
    name: str
    price_cents: int
    discount: int | None = None


@app.get("/raw")
def read_raw():
    return row


@app.get("/filtered", response_model=ProductRead)
def read_filtered():
    return row


@app.get("/compact", response_model=ProductRead, response_model_exclude_none=True)
def read_compact():
    return row


@app.get("/broken", response_model=ProductRead)
def read_broken():
    return {"sku": "CBL-001"}
```

Run the example in one terminal:

```bash
python -m uvicorn response_model:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/raw
curl http://127.0.0.1:8000/filtered
curl http://127.0.0.1:8000/compact
curl -i http://127.0.0.1:8000/broken
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"supplier_cost_cents":700}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"discount":null}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290}

500 text/plain
Internal Server Error
```

The raw route leaked the supplier cost; the filtered one did not, and it added `discount` with null. The last route returned incomplete data, so FastAPI refused to send it and answered 500: the mistake is in the server, not in the client.

## Common errors

Returning a dictionary with an annotation of a model: the editor complains, so prefer `response_model`. Seeing 500 in a route that works in the code: read the server terminal, which has a ResponseValidationError. Expecting `response_model` to protect logs: it only filters the HTTP answer.

## Safety

Declare the output in every route that returns stored data. Otherwise, a new internal column shows up in the API on the day it is created.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Put `response_model=list[ProductRead]` in GET /products and `response_model=ProductRead` in GET /products/{sku} and in POST /products. Confirm that the supplier cost disappeared from all three.

## Summary

The response model is a contract: it filters, validates and documents what leaves the server.

## Navigation

[Guide](../../../README.md) · [Previous: Separate Input and Output Models](../input-output-models/README.md) · [Next: Reading Validation Errors (422)](../validation-errors/README.md)
