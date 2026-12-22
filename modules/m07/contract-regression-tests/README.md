# Contract and Regression Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare responses and the OpenAPI document against fixed expected cases

## Prerequisites

[Fixtures, Factories and Fictional Data](../fixtures-and-factories/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A regression is something that worked and stopped working. A contract test compares the application with a file of expected cases, reviewed by a person and kept in Git. A change in the file appears in the review, and so the change of the contract becomes a decision.

There are two parts. Fixed cases compare the status and the body of real requests. The comparison of OpenAPI finds a removed route, a new required parameter or a renamed field.

The complete OpenAPI document changes with each new description or library version. Compare a summary with what clients depend on: operations, parameters, statuses and fields.

## Examples

The application is `reorder_app.py`, from the first lesson of this module. The expected cases are in `contract.json`:

The example is the file `inventory-service/steps/m07/examples/test_contract.py`:

```python
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from reorder_app import app

client = TestClient(app)
EXPECTED = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", EXPECTED["responses"], ids=lambda case: case["path"])
def test_fixed_responses(case):
    response = client.get(case["path"])
    assert (response.status_code, response.json()) == (case["status"], case["body"])


def summarize(document):
    """Only what clients depend on, so that a new description does not break the test."""
    return {
        "operations": {f"{method.upper()} {path}": {
            "parameters": {p["name"]: [p["required"], p["schema"]["type"]] for p in operation.get("parameters", [])},
            "statuses": sorted(operation["responses"]),
        } for path, operations in document["paths"].items() for method, operation in operations.items()},
        "models": {name: sorted(document["components"]["schemas"][name]["properties"]) for name in ["ReorderOut"]},
    }


def test_openapi_did_not_change():
    assert summarize(client.get("/openapi.json").json()) == EXPECTED["openapi"]
```

`inventory-service/steps/m07/examples/contract.json`:

```json
{
  "responses": [
    {
      "path": "/reorder?quantity=5&minimum=30",
      "status": 200,
      "body": {"quantity_to_order": 30}
    },
    {
      "path": "/reorder?quantity=29&minimum=30&pack_size=4",
      "status": 200,
      "body": {"quantity_to_order": 4}
    }
  ],
  "openapi": {
    "operations": {
      "GET /reorder": {
        "parameters": {"quantity": [true, "integer"], "minimum": [true, "integer"], "pack_size": [false, "integer"]},
        "statuses": ["200", "422"]
      }
    },
    "models": {"ReorderOut": ["quantity_to_order"]}
  }
}
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_contract.py
```

```text
... [100%]
3 passed
```

## Expected results

The three tests passed, so the application still answers as the file says. Rename `quantity_to_order` in the model and the function, and the tests show exactly what clients would lose.

## Common errors

Generating the expected file from the application and accepting without reading: the test starts to protect the error. Putting dates or random values in the cases: they never match. A file with hundreds of cases: choose a few, with a reason for each.

## Safety

The expected file is public with the repository, so it must contain only fictional data. A contract test does not say whether the behavior is good; it says that it changed.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Write a test that compares the paths and the methods of `main.py` with a fixed dictionary, and another for the required fields of `ProductOut`. Then add an optional parameter to a route: decide whether the test should fail.

To compare with the reference, read the folder `solution` and run its tests:

```bash
python -m pytest -q inventory-service/steps/m07/solution
```

```text
........... [100%]
11 passed
```

## Summary

Keep the expected contract in a reviewed file, and compare what clients depend on.

## Navigation

[Guide](../../../README.md) · [Previous: Fixtures, Factories and Fictional Data](../fixtures-and-factories/README.md)
