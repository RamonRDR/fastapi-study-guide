# Serialization, Aliases and JSON Mode

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Control serialization with aliases, model_dump and JSON mode

## Prerequisites

[Reading Validation Errors (422)](../validation-errors/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Serialization turns the object into something that can travel. `model_dump()` keeps Python types, such as `Decimal` and `date`; `model_dump(mode="json")` returns only what JSON has.

An alias is the public name of a field. With `alias_generator=to_camel`, the code uses `weight_kg` and the JSON uses `weightKg`. `populate_by_name=True` lets your own code create the object with the Python name.

FastAPI answers with the aliases by default. When you call `model_dump` yourself, the aliases appear only with `by_alias=True`.

## Examples

The same object as an answer, as dictionaries and as input:

The example is the file `inventory-service/steps/m02/examples/serialization.py`:

```python
from datetime import date
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

app = FastAPI(title="Serialization")


class Product(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    sku: str
    weight_kg: Decimal
    available_from: date


product = Product(sku="CBL-001", weight_kg=Decimal("0.050"), available_from=date(2026, 1, 15))


@app.get("/product")
def read_product() -> Product:
    return product


@app.get("/dumps")
def show_dumps():
    return {
        "python": str(product.model_dump()),
        "json": product.model_dump(mode="json"),
        "byAlias": product.model_dump(mode="json", by_alias=True, exclude={"sku"}),
    }


@app.post("/product")
def receive_product(received: Product) -> Product:
    return received
```

The request body is in the file `inventory-service/steps/m02/requests/camel.json`:

```json
{
  "sku": "CBL-002",
  "weightKg": "0.120",
  "availableFrom": "2026-02-01"
}
```

Run the example in one terminal:

```bash
python -m uvicorn serialization:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/product
curl http://127.0.0.1:8000/dumps
curl -X POST http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/camel.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","weightKg":"0.050","availableFrom":"2026-01-15"}

200 application/json
{"python":"{'sku': 'CBL-001', 'weight_kg': Decimal('0.050'), 'available_from': datetime.date(2026, 1, 15)}","json":{"sku":"CBL-001","weight_kg":"0.050","available_from":"2026-01-15"},"byAlias":{"weightKg":"0.050","availableFrom":"2026-01-15"}}

200 application/json
{"sku":"CBL-002","weightKg":"0.120","availableFrom":"2026-02-01"}
```

In the `python` text you can see `Decimal` and `datetime.date`; in the `json` one, only texts. The input came with the public names and the answer kept them.

## Common errors

Passing a `model_dump()` with dates to `json.dumps`: it fails, so use the JSON mode. Mixing two naming styles in the same API: choose one and apply it with a base class. Changing an alias in a published API: for the client, the field disappeared.

## Safety

`exclude` in the dump is useful, but easy to forget in one of the calls. For fields that must never leave, use an output model without them.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Create `ApiModel`, with `alias_generator=to_camel`, `populate_by_name=True` and `extra="forbid"`, and make your models inherit from it. In `ProductRead`, use `extra="ignore"`, because the stored rows have internal fields. Check that the answers now use `priceCents`.

## Summary

Python names inside, public names outside: aliases translate, and the JSON mode makes the values transportable.

## Navigation

[Guide](../../../README.md) · [Previous: Reading Validation Errors (422)](../validation-errors/README.md) · [Next: Partial Updates with PATCH](../partial-updates/README.md)
