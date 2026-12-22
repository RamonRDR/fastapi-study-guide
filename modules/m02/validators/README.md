# Field and Model Validators

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write field and model validators for rules that types alone cannot express

## Prerequisites

[Nested Models and Collections](../nested-models/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Some rules do not fit in a type: cleaning a text, or comparing two fields. For them you write validators, which are methods of the model.

`field_validator` receives the value of one field and must return the value to keep. By default it runs after the type check, so the value already has the right type.

`model_validator(mode="after")` runs when all fields are valid, and it can compare them. It returns `self`. In both cases, refuse the data with `ValueError`; Pydantic turns it into a validation error.

## Examples

A promotion cleans its SKU and checks its period:

The example is the file `inventory-service/steps/m02/examples/validators.py`:

```python
from datetime import date

from fastapi import FastAPI
from pydantic import BaseModel, field_validator, model_validator

app = FastAPI(title="Validators")


class Promotion(BaseModel):
    sku: str
    starts: date
    ends: date

    @field_validator("sku")
    @classmethod
    def normalize_sku(cls, value: str) -> str:
        value = value.strip().upper()
        if "-" not in value:
            raise ValueError("the SKU needs a hyphen")
        return value

    @model_validator(mode="after")
    def check_period(self):
        if self.ends < self.starts:
            raise ValueError("ends must not be before starts")
        return self


@app.post("/promotions")
def create_promotion(promotion: Promotion):
    return promotion
```

The request body is in the file `inventory-service/steps/m02/requests/promotion.json`:

```json
{
  "sku": " cbl-001 ",
  "starts": "2026-03-01",
  "ends": "2026-03-31"
}
```

The request body is in the file `inventory-service/steps/m02/requests/promotion-bad.json`:

```json
{
  "sku": "CBL-001",
  "starts": "2026-03-31",
  "ends": "2026-03-01"
}
```

Run the example in one terminal:

```bash
python -m uvicorn validators:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST http://127.0.0.1:8000/promotions -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/promotion.json"
curl -i -X POST http://127.0.0.1:8000/promotions -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/promotion-bad.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","starts":"2026-03-01","ends":"2026-03-31"}

422 application/json
{"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, ends must not be before starts","input":{"sku":"CBL-001","starts":"2026-03-31","ends":"2026-03-01"},"ctx":{"error":{}}}]}
```

The SKU arrived with spaces and lower case and came out normalized. In the second answer, `loc` is only body, because the error belongs to the whole model and not to one field.

## Common errors

Forgetting to return the value: the field becomes None. Raising HTTPException inside a model: the model should not know about HTTP, so raise ValueError. Consulting a database in a validator: keep there only rules that depend on the data itself.

## Safety

The message of your ValueError goes to the client. Write what is wrong with the data, without internal details.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Add to `NewProduct` a `field_validator` for the name that removes extra spaces, with `" ".join(value.split())`, and refuses a name that ends up blank. Test it with a name made only of spaces.

## Summary

One field: `field_validator`. Several fields together: `model_validator`. To refuse: `ValueError`.

## Navigation

[Guide](../../../README.md) · [Previous: Nested Models and Collections](../nested-models/README.md) · [Next: Separate Input and Output Models](../input-output-models/README.md)
