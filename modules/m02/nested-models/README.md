# Nested Models and Collections

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Model nested objects, lists and dictionaries in request bodies

## Prerequisites

[Field Types and Constraints](../field-types-and-constraints/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A field can be another model. The JSON then has an object inside an object, and each level is validated by its own class.

`list[OrderItem]` is a list in which every element follows the model. `dict[str, str]` is an object whose keys are free, useful for labels, but it documents little: prefer a model when you know the names.

The error location follows the path to the problem. Lists appear with the position, starting from zero.

## Examples

An order with an address, a list of items and free labels:

The example is the file `inventory-service/steps/m02/examples/nested_models.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Nested models")


class Address(BaseModel):
    city: str
    street: str


class OrderItem(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    deliver_to: Address
    items: list[OrderItem] = Field(min_length=1)
    labels: dict[str, str] = {}


@app.post("/orders")
def create_order(order: Order):
    units = sum(item.quantity for item in order.items)
    return {"city": order.deliver_to.city, "units": units, "labels": order.labels}
```

The request body is in the file `inventory-service/steps/m02/requests/order.json`:

```json
{
  "deliver_to": {
    "city": "Recife",
    "street": "Rua das Flores, 10"
  },
  "items": [
    {
      "sku": "CBL-001",
      "quantity": 2
    },
    {
      "sku": "LMP-001",
      "quantity": 1
    }
  ],
  "labels": {
    "channel": "store"
  }
}
```

The request body is in the file `inventory-service/steps/m02/requests/order-bad.json`:

```json
{
  "deliver_to": {
    "city": "Recife"
  },
  "items": [
    {
      "sku": "CBL-001",
      "quantity": 2
    },
    {
      "sku": "LMP-001",
      "quantity": 0
    }
  ]
}
```

Run the example in one terminal:

```bash
python -m uvicorn nested_models:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/order.json"
curl -i -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/order-bad.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"city":"Recife","units":3,"labels":{"channel":"store"}}

422 application/json
{"detail":[{"type":"missing","loc":["body","deliver_to","street"],"msg":"Field required","input":{"city":"Recife"}},{"type":"greater_than","loc":["body","items",1,"quantity"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}}]}
```

In the code, the items are objects, so `item.quantity` works. In the second answer, one error is in the street of the address and the other in the item at position 1, the second of the list.

## Common errors

Accepting an empty list without noticing: use `min_length=1` in the list when at least one element is required. Expecting to find the first item at position 1: positions start at zero. Models with many levels: they become hard to use and to change, so keep them shallow.

## Safety

Limit the size of lists too, with `max_length`. One request with a million items costs memory and time.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Create the model `Dimensions`, with `width_mm` and `height_mm`, both above zero, and add `dimensions: Dimensions | None = None` to `NewProduct`. Create a product with dimensions and another without.

## Summary

Models can contain models and lists of models, and `loc` shows the way to the invalid value.

## Navigation

[Guide](../../../README.md) · [Previous: Field Types and Constraints](../field-types-and-constraints/README.md) · [Next: Field and Model Validators](../validators/README.md)
