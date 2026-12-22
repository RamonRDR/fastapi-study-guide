# Pydantic v2 Models

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Define Pydantic v2 models with typed fields and create instances from JSON

## Prerequisites

[Route Order, Conflicts and Method Semantics](../../m01/route-order-and-methods/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A Pydantic model is a class with typed fields. Creating an instance checks and converts the data, so an object that exists is an object with valid data.

There are three common ways in: keyword arguments, `model_validate` for a dictionary and `model_validate_json` for JSON text. The way out is `model_dump`, which returns a dictionary, or `model_dump_json`, which returns text.

FastAPI uses the same mechanism: it reads the JSON body, validates it with your model and delivers the instance to the function.

## Examples

Two routes create a model inside the code, and the third receives one:

The example is the file `inventory-service/steps/m02/examples/pydantic_basics.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Pydantic basics")


class Product(BaseModel):
    sku: str
    name: str
    price_cents: int
    active: bool = True


@app.get("/from-python")
def from_python():
    product = Product(sku="CBL-001", name="USB-C cable 1 m", price_cents=1290)
    return {"type": type(product).__name__, "price": product.price_cents, "data": product.model_dump()}


@app.get("/from-json")
def from_json():
    text = '{"sku": "LMP-001", "name": "Desk lamp", "price_cents": "8990", "active": false}'
    return Product.model_validate_json(text)


@app.post("/products")
def create_product(product: Product):
    return product
```

The request body is in the file `inventory-service/steps/m02/requests/basic.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

Run the example in one terminal:

```bash
python -m uvicorn pydantic_basics:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/from-python
curl http://127.0.0.1:8000/from-json
curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/basic.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"type":"Product","price":1290,"data":{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"active":true}}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","price_cents":8990,"active":false}

200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","price_cents":2490,"active":true}
```

In the second answer, the text 8990 became a number: by default, Pydantic converts when the meaning is clear. The field `active` appears in every answer, because it has a default value.

## Common errors

Changing a field afterwards and expecting validation: assignment is not checked by default. Using `dict(...)` or the old method `.dict()` from version 1: use `model_dump`. Forgetting the type hint, as in `quantity = 0`: Pydantic refuses to create the class.

## Safety

Conversion is convenient, but it can hide mistakes from the client. For values where text and number must not be confused, Pydantic has a strict mode, `Field(strict=True)`.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Check that the application answers:

```bash
curl http://127.0.0.1:8000/health
```

Then open /docs, expand POST /products and compare the schema with the class `NewProduct`. Which fields are required? Add `active: bool = True` to the class, restart and look again.

## Summary

A model turns outside data into an object with known types, or refuses it.

## Navigation

[Guide](../../../README.md) · [Next: Field Types and Constraints](../field-types-and-constraints/README.md)
