# Organizing with APIRouter

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Split the service into routers with prefixes, tags and shared dependencies

## Prerequisites

[Sub-dependencies, Caching and Annotated Aliases](../sub-dependencies/README.md), with the environment active and the terminal in the repository folder.

## Concepts

When the file grows, group the routes by subject. An `APIRouter` works like the application, but it does nothing alone: the application includes it with `include_router`.

The router keeps what its routes share: `prefix` for the start of the path, `tags` for the grouping in the documentation and `dependencies` for checks whose result no route needs to receive.

`include_router` can add another prefix. In the example, the warehouse routes are under /admin, and their file does not know that.

## Examples

An application in three files, inside the folder `routers_app`:

The example is the file `inventory-service/steps/m03/examples/routers_app/main.py`:

```python
from fastapi import FastAPI

from routers_app import products, warehouses

app = FastAPI(title="Routers")
app.include_router(products.router)
app.include_router(warehouses.router, prefix="/admin")
```

`inventory-service/steps/m03/examples/routers_app/products.py`:

```python
from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products():
    return ["CBL-001", "LMP-001"]


@router.get("/{sku}")
def read_product(sku: str):
    return {"sku": sku}
```

`inventory-service/steps/m03/examples/routers_app/warehouses.py`:

```python
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException


def require_practice_header(x_practice: Annotated[str | None, Header()] = None):
    if x_practice != "yes":
        raise HTTPException(400, "Send the X-Practice header with the value yes.")


router = APIRouter(prefix="/warehouses", tags=["warehouses"], dependencies=[Depends(require_practice_header)])


@router.get("")
def list_warehouses():
    return [{"id": 1, "city": "Recife"}]
```

Run the example in one terminal:

```bash
python -m uvicorn routers_app.main:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/admin/warehouses
curl http://127.0.0.1:8000/admin/warehouses -H "X-Practice: yes"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
["CBL-001","LMP-001"]

200 application/json
{"sku":"CBL-001"}

400 application/json
{"detail":"Send the X-Practice header with the value yes."}

200 application/json
[{"id":1,"city":"Recife"}]
```

The products have the path of their router. The warehouses received the two prefixes, and the check in `dependencies` refused the request without the header before the route ran.

## Common errors

Route not found after the split: the router was not included, or the prefix was repeated in the decorator. A path that ends with a slash in one place and not in another: FastAPI redirects, which is confusing in clients, so choose one form. A circular import: a router should not import the file that creates the application.

## Safety

A router-level dependency protects all its routes, including future ones. It is safer than remembering the check in each function. The header in this example is only for practice and is not authentication.

## Guided activity

Work in the file `inventory-service/steps/m03/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

In the start folder, create a folder `inventory`, with `main.py` and `products.py`. Move the product routes to an `APIRouter` and include it. From now on, run `inventory.main:app` instead of `main:app` in the command.

## Summary

One router per subject, with its prefix, tags and dependencies, and an application that only assembles the parts.

## Navigation

[Guide](../../../README.md) · [Previous: Sub-dependencies, Caching and Annotated Aliases](../sub-dependencies/README.md) · [Next: Settings and Environment Variables](../settings/README.md)
