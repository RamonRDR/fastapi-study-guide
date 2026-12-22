# Partial Updates with PATCH

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Apply partial updates with exclude_unset without overwriting missing fields

## Prerequisites

[Serialization, Aliases and JSON Mode](../serialization/README.md), with the environment active and the terminal in the repository folder.

## Concepts

In a PATCH, a missing field means do not touch it, and a field with null means erase it. The model needs to tell the two apart.

Pydantic remembers which fields the client sent. `model_dump(exclude_unset=True)` returns only those, even if a sent value is equal to the default.

In the patch model every field has a default, so none is required. Those defaults are never used: `exclude_unset` leaves them out. A field that may not be null, such as the price, keeps its type without None, so an explicit null gets 422.

## Examples

The product changes its price first and then erases its note:

The example is the file `inventory-service/steps/m02/examples/partial_updates.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Partial updates")


class Product(BaseModel):
    name: str
    price_cents: int = Field(gt=0)
    note: str | None = None


class ProductPatch(BaseModel):
    name: str = "unused"
    price_cents: int = Field(default=1, gt=0)
    note: str | None = None


stored = {"value": Product(name="USB-C cable 1 m", price_cents=1290, note="Blue box")}


@app.get("/product")
def read_product() -> Product:
    return stored["value"]


@app.patch("/product")
def update_product(patch: ProductPatch) -> Product:
    changes = patch.model_dump(exclude_unset=True)
    stored["value"] = stored["value"].model_copy(update=changes)
    return stored["value"]
```

The request body is in the file `inventory-service/steps/m02/requests/patch-price.json`:

```json
{
  "price_cents": 1190
}
```

The request body is in the file `inventory-service/steps/m02/requests/patch-note.json`:

```json
{
  "note": null
}
```

The request body is in the file `inventory-service/steps/m02/requests/practice-create.json`:

```json
{
  "sku": "CBL-002",
  "name": "  HDMI   cable 2 m ",
  "category": "cables",
  "priceCents": 2490,
  "quantity": 40,
  "dimensions": {
    "widthMm": 90,
    "heightMm": 180
  }
}
```

The request body is in the file `inventory-service/steps/m02/requests/practice-patch.json`:

```json
{
  "priceCents": 1190
}
```

The request body is in the file `inventory-service/steps/m02/requests/empty.json`:

```json
{}
```

The request body is in the file `inventory-service/steps/m02/requests/blank-name.json`:

```json
{
  "name": "   "
}
```

Run the example in one terminal:

```bash
python -m uvicorn partial_updates:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X PATCH http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/patch-price.json"
curl -X PATCH http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/patch-note.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"name":"USB-C cable 1 m","price_cents":1190,"note":"Blue box"}

200 application/json
{"name":"USB-C cable 1 m","price_cents":1190,"note":null}
```

The first PATCH changed only the price and kept the note. The second sent null for the note, and only it was erased.

## Common errors

Using `model_dump()` without `exclude_unset`: every field that was not sent goes back to the default. Using `exclude_none` instead: the client can no longer erase anything. Trusting `model_copy(update=...)` to validate: it does not, so the patch model has to carry the rules.

## Safety

Two clients changing the same product at the same time can undo each other's work. The module on errors and responses shows ETag, one way to notice it.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Create `ProductPatch`, with name, price and quantity, and add PATCH /products/{sku}. With a `model_validator`, refuse an empty body by checking `model_fields_set`. Apply the name rule here too: put the cleaning in a function and call it from the validators of both models, so that a PATCH cannot store what a POST refuses. The files practice-create, practice-patch, empty and blank-name, in the requests folder, serve as tests.

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/practice-create.json"
curl -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/practice-patch.json"
curl -i -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/empty.json"
curl -i -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/blank-name.json"
```

The responses, in order:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120,"dimensions":null}]

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","category":"cables","priceCents":2490,"quantity":40,"dimensions":{"widthMm":90,"heightMm":180}}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1190,"quantity":120,"dimensions":null}

422 application/json
{"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, send at least one field","input":{},"ctx":{"error":{}}}]}

422 application/json
{"detail":[{"type":"value_error","loc":["body","name"],"msg":"Value error, the name must not be blank","input":"   ","ctx":{"error":{}}}]}
```

## Summary

The PATCH model has no required fields, and `exclude_unset=True` applies only what the client sent.

## Navigation

[Guide](../../../README.md) · [Previous: Serialization, Aliases and JSON Mode](../serialization/README.md)
