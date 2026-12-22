# Receiving a Request Body

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Accept a JSON request body and combine it with path and query parameters

## Prerequisites

[Validating Parameters with Path and Query](../parameter-validation/README.md), with the environment active and the terminal in the repository folder.

## Concepts

GET sends its data in the URL; to create or replace something, the client sends a JSON body. You describe that body with a class that inherits from Pydantic's `BaseModel`.

FastAPI looks at each argument: if the name is in the path, it is a path parameter; if the type is a model, it is the body; if it is a simple type, it is a query parameter. The three can appear in the same function.

Inside the function you receive an object, not a dictionary: use `entry.quantity`. The next module goes deeper into models.

## Examples

The route combines a warehouse number in the path, an optional query parameter and a JSON body.

The example is the file `inventory-service/steps/m01/examples/request_body_basics.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Request body")


class StockEntry(BaseModel):
    sku: str
    quantity: int
    note: str | None = None


@app.post("/warehouses/{warehouse_id}/entries")
def add_entry(warehouse_id: int, entry: StockEntry, dry_run: bool = False):
    return {"warehouseId": warehouse_id, "dryRun": dry_run, "entry": entry, "boxes": entry.quantity // 10}
```

The request body is in the file `inventory-service/steps/m01/requests/entry.json`:

```json
{
  "sku": "CBL-001",
  "quantity": 25
}
```

The request body is in the file `inventory-service/steps/m01/requests/entry-invalid.json`:

```json
{
  "sku": "CBL-001",
  "quantity": "many"
}
```

Run the example in one terminal:

```bash
python -m uvicorn request_body_basics:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST "http://127.0.0.1:8000/warehouses/3/entries?dry_run=true" -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/entry.json"
curl -i -X POST http://127.0.0.1:8000/warehouses/3/entries -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/entry-invalid.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"warehouseId":3,"dryRun":true,"entry":{"sku":"CBL-001","quantity":25,"note":null},"boxes":2}

422 application/json
{"detail":[{"type":"int_parsing","loc":["body","quantity"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"many"}]}
```

The model filled in `note` with null, because the field has a default. The second body has text where a number is required, so the answer is 422 and `loc` starts with body.

## Common errors

Forgetting the Content-Type header: curl then sends the body as form data and FastAPI answers 422. The file is not found by curl: run the command in the repository folder. JSON with single quotes or a comma after the last field: it is not valid JSON.

## Safety

The model checks types, not intentions: a quantity of minus 500 is still an integer. Treat everything in the body as untrusted data until you have rules for it.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Create two models: `ProductData`, with name, category, priceCents and quantity (default 0), and `NewProduct`, which inherits from it and adds sku. Give the sku the same format as in the path, with `sku: str = Field(pattern=...)` and `Field` imported from `pydantic`; otherwise you could create a product that no other route accepts. Then add POST /products, which receives a `NewProduct`, stores `product.model_dump()` in the dictionary and returns it.

For the test, use the file `inventory-service/steps/m01/requests/new-product.json` as the body.

## Summary

Declare the body as a Pydantic model, and FastAPI reads the JSON, validates it and delivers an object.

## Navigation

[Guide](../../../README.md) · [Previous: Validating Parameters with Path and Query](../parameter-validation/README.md) · [Next: Choosing Status Codes](../status-codes/README.md)
