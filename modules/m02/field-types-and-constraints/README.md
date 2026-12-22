# Field Types and Constraints

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Constrain fields with Field, annotated types and standard types

## Prerequisites

[Pydantic v2 Models](../pydantic-basics/README.md), with the environment active and the terminal in the repository folder.

## Concepts

`Field` adds rules to a field: `min_length` and `max_length` for text, `gt`, `ge`, `lt` and `le` for numbers, and `pattern` for a format.

Many rules are already types. `date` accepts only real dates, `Decimal` keeps exact decimal numbers, and `Literal` accepts only the listed values.

When a rule repeats, give it a name with `Annotated`. In the example, `Sku` is a type that carries its pattern and description, and any model can use it.

## Examples

A product with a named type, limited texts, a closed list and an exact weight:

The example is the file `inventory-service/steps/m02/examples/field_types_and_constraints.py`:

```python
from datetime import date
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Field types and constraints")

Sku = Annotated[str, Field(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")]


class Product(BaseModel):
    sku: Sku
    name: str = Field(min_length=1, max_length=80)
    unit: Literal["piece", "box"] = "piece"
    price_cents: int = Field(gt=0)
    weight_kg: Decimal = Field(gt=0, max_digits=6, decimal_places=3)
    available_from: date


@app.post("/products")
def create_product(product: Product):
    return product
```

The request body is in the file `inventory-service/steps/m02/requests/field-ok.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "unit": "box",
  "price_cents": 2490,
  "weight_kg": "0.120",
  "available_from": "2026-02-01"
}
```

The request body is in the file `inventory-service/steps/m02/requests/field-bad.json`:

```json
{
  "sku": "cable",
  "name": "",
  "unit": "bag",
  "price_cents": 0,
  "weight_kg": "0.12345",
  "available_from": "2026-02-30"
}
```

Run the example in one terminal:

```bash
python -m uvicorn field_types_and_constraints:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/field-ok.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/field-bad.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","unit":"box","price_cents":2490,"weight_kg":"0.120","available_from":"2026-02-01"}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["body","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cable","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}},{"type":"string_too_short","loc":["body","name"],"msg":"String should have at least 1 character","input":"","ctx":{"min_length":1}},{"type":"literal_error","loc":["body","unit"],"msg":"Input should be 'piece' or 'box'","input":"bag","ctx":{"expected":"'piece' or 'box'"}},{"type":"greater_than","loc":["body","price_cents"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}},{"type":"decimal_max_places","loc":["body","weight_kg"],"msg":"Decimal input should have no more than 3 decimal places","input":"0.12345","ctx":{"decimal_places":3}},{"type":"date_from_datetime_parsing","loc":["body","available_from"],"msg":"Input should be a valid date or datetime, day value is outside expected range","input":"2026-02-30","ctx":{"error":"day value is outside expected range"}}]}
```

The second body has a problem in every field, and Pydantic reported all of them at once, so the client can fix everything in one attempt. The weight came back as text to keep its three decimal places.

## Common errors

Using `float` for money or measures that need exact digits: use integers in cents or `Decimal`. A `min_length=1` that lets a name made only of spaces through: length counts spaces, and the lesson on validators shows how to clean them. Putting the rule only in the front end: other clients do not go through it.

## Safety

Give texts a maximum size. Without one, a client can send megabytes in a field that should hold a name.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

In `NewProduct`, apply the SKU pattern, limit the name to 80 characters, require a price above zero and a quantity of zero or more. Send invalid values and read each message.

## Summary

Use precise types first, `Field` for limits and `Annotated` to give a repeated rule a name.

## Navigation

[Guide](../../../README.md) · [Previous: Pydantic v2 Models](../pydantic-basics/README.md) · [Next: Nested Models and Collections](../nested-models/README.md)
