# Reviewing a Contract Change

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare two OpenAPI documents and classify each change as compatible or breaking

## Prerequisites

[Customizing the OpenAPI Document](../customizing-openapi/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A change is compatible when the clients that exist today continue to work without any change. It is breaking when some of them stop.

For what the client sends, asking for more breaks: a new required parameter, a smaller limit. For what the client receives, giving less breaks: a removed field, another type, another unit. Adding an optional parameter, a field in the answer or an operation is normally compatible.

Some changes do not appear in the document: another order, another meaning, a status that now happens. A tool finds the first group, and a person reviews the second.

## Examples

The example has two versions of an API and a small function that compares their documents:

The example is the file `inventory-service/steps/m09/examples/contract_review.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

old, new = FastAPI(version="1.0.0"), FastAPI(version="1.1.0")


class OldProduct(BaseModel):
    sku: str
    price: float


class NewProduct(BaseModel):
    sku: str
    price_cents: int
    currency: str = "BRL"


@old.get("/products", operation_id="list")
def old_list(limit: int = 20) -> list[OldProduct]: ...


@old.delete("/products", operation_id="clear")
def old_clear(): ...


@new.get("/products", operation_id="list")
def new_list(warehouse: str, limit: int = 20, offset: Annotated[int, Query()] = 0) -> list[NewProduct]: ...


@new.get("/warehouses", operation_id="warehouses")
def new_warehouses() -> list[str]: ...


def operations(document):
    return {f"{method.upper()} {path}": operation
            for path, methods in document["paths"].items() for method, operation in methods.items()}


def answer_fields(document, operation):
    schema = operation["responses"]["200"]["content"]["application/json"]["schema"]
    name = schema.get("items", schema).get("$ref", "").rpartition("/")[2]
    return set(document["components"]["schemas"][name]["properties"]) if name else set()


def review(before, after):
    """Return each change with True for compatible and False for breaking."""
    was, now = operations(before), operations(after)
    changes = [(f"{name}: operation removed", False) for name in was.keys() - now.keys()]
    changes += [(f"{name}: operation added", True) for name in now.keys() - was.keys()]
    for name in was.keys() & now.keys():
        old_parameters = {p["name"]: p["required"] for p in was[name].get("parameters", [])}
        new_parameters = {p["name"]: p["required"] for p in now[name].get("parameters", [])}
        changes += [(f"{name}: parameter {p} removed", False) for p in old_parameters.keys() - new_parameters.keys()]
        for parameter, required in new_parameters.items():
            if required and not old_parameters.get(parameter, False):
                changes.append((f"{name}: parameter {parameter} is now required", False))
            elif parameter not in old_parameters:
                changes.append((f"{name}: optional parameter {parameter} added", True))
        old_fields, new_fields = answer_fields(before, was[name]), answer_fields(after, now[name])
        changes += [(f"{name}: field {field} removed", False) for field in old_fields - new_fields]
        changes += [(f"{name}: field {field} added", True) for field in new_fields - old_fields]
    return sorted(changes)


app = FastAPI(title="Contract review")


@app.get("/review")
def show_review():
    changes = review(old.openapi(), new.openapi())
    return {"breaking": [text for text, compatible in changes if not compatible],
            "compatible": [text for text, compatible in changes if compatible]}
```

Run the example in one terminal:

```bash
python -m uvicorn contract_review:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/review
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"breaking":["DELETE /products: operation removed","GET /products: field price removed","GET /products: parameter warehouse is now required"],"compatible":["GET /products: field currency added","GET /products: field price_cents added","GET /products: optional parameter offset added","GET /warehouses: operation added"]}
```

There are three breaking changes and four compatible ones. The change of `price` to `price_cents` appears as one field removed and another added: for who reads `price`, it broke. This small function compares operations, parameters and the names of the fields; it does not see types or limits.

## Common errors

Thinking that adding is always compatible: a new value in an enum surprises who treats each value. Changing the type of a field and keeping the name: this is breaking, and this function does not see it. Reviewing only the code: ask for the comparison of the document in each review.

## Safety

Removing a field that leaked a secret is breaking and must be done immediately. Security comes before compatibility; then tell the clients.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Your next change is to replace `price` in float with `price_cents` in an integer. Write whether it is compatible, who it affects, and which two steps would avoid breaking anybody. The next lessons apply this decision.

## Summary

Asking for more or giving less breaks clients; compare the two documents before deciding.

## Navigation

[Guide](../../../README.md) · [Previous: Customizing the OpenAPI Document](../customizing-openapi/README.md) · [Next: API Versioning Strategies](../versioning-strategies/README.md)
