# A Testing Strategy for APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose what to test at the unit, API and contract levels

## Prerequisites

[Secrets, Rate Limits and Hardening](../../m06/secrets-and-hardening/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Tests give confidence to change the code. Each level answers a different question. A unit test checks one rule without HTTP: it is fast and can cover many cases. An API test sends a request and checks the route, the validation and the answer together. A contract test checks what clients depend on: names, types and statuses.

Put many cases in the level where they are cheap. Test the rule with many values at the unit level, and use a few API tests to confirm that the route calls the rule. Do not repeat every value in both.

pytest finds the files that start with `test_` and runs the functions that start with `test_`. A test is a normal `assert`. `parametrize` runs the same test with several values.

## Examples

The three levels of a small application, in one file:

The example is the file `inventory-service/steps/m07/examples/test_strategy.py`:

```python
import pytest
from fastapi.testclient import TestClient
from reorder_app import app, quantity_to_order

client = TestClient(app)


# Unit level: many cases of the rule, without HTTP.
@pytest.mark.parametrize(("quantity", "minimum", "expected"), [(50, 30, 0), (30, 30, 0), (29, 30, 10), (5, 30, 30)])
def test_rule(quantity, minimum, expected):
    assert quantity_to_order(quantity, minimum, pack_size=10) == expected


# API level: one success and one refusal, to check the wiring and the validation.
def test_endpoint():
    response = client.get("/reorder", params={"quantity": 5, "minimum": 30})
    assert (response.status_code, response.json()) == (200, {"quantity_to_order": 30})


def test_negative_quantity_is_refused():
    assert client.get("/reorder", params={"quantity": -1, "minimum": 30}).status_code == 422


# Contract level: the names and types that clients depend on.
def test_contract():
    schema = client.get("/openapi.json").json()["components"]["schemas"]["ReorderOut"]
    assert schema["required"] == ["quantity_to_order"]
    assert schema["properties"]["quantity_to_order"]["type"] == "integer"
```

`inventory-service/steps/m07/examples/reorder_app.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Reorder")


class ReorderOut(BaseModel):
    quantity_to_order: int


def quantity_to_order(quantity: int, minimum: int, pack_size: int) -> int:
    """Whole packs needed to reach the minimum again."""
    missing = max(minimum - quantity, 0)
    return -(-missing // pack_size) * pack_size


@app.get("/reorder")
def reorder(quantity: Annotated[int, Query(ge=0)], minimum: Annotated[int, Query(ge=0)],
            pack_size: Annotated[int, Query(ge=1)] = 10) -> ReorderOut:
    return ReorderOut(quantity_to_order=quantity_to_order(quantity, minimum, pack_size))
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_strategy.py
```

```text
....... [100%]
7 passed
```

## Expected results

Seven points are seven tests: four cases of the rule, two of the endpoint and one of the contract. The values around the minimum, 30 and 29, are the most useful, because errors live at the limits.

## Common errors

Testing only the happy path: also test refusals. Testing how the code is written, and not what it does: the test breaks at each refactoring. Looking for 100% coverage: a line that ran is not a line that was checked. A test that never failed: break the code once to see it fail.

## Safety

Tests must not reach production: no real database, no real service, no real data. Use invented names and values.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

The function `remaining` calculates the stock after an exit. Test it at the unit level with values around the limit, including an exit that takes everything. Read its description to know what is expected. One of your tests should fail: that is the planted error. Correct it and see the test pass.

## Summary

Many cases in the unit level, a few in the API, and the contract for what clients see.

## Navigation

[Guide](../../../README.md) · [Next: Testing with TestClient](../test-client/README.md)
