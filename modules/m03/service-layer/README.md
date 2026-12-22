# Separating Routes, Services and Repositories

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Move business rules out of path operations into testable services

## Prerequisites

[Lifespan: Startup and Shutdown](../lifespan/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A route that reads the request, applies rules, writes data and builds the answer is hard to test and to reuse. The usual division has three parts.

The route translates HTTP: it receives data and chooses the status. The service has the business rules and does not know that HTTP exists. The repository stores and reads, without rules.

The parts talk through ordinary Python. The service raises its own exceptions, such as `NotEnoughStock`, and the route decides that this one means 409.

## Examples

Taking units from the stock, with the rule in the service:

The example is the file `inventory-service/steps/m03/examples/service_layer.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query

app = FastAPI(title="Service layer")


class StockRepository:
    """Only stores and reads. No rules here."""

    def __init__(self):
        self.rows = {"CBL-001": 5}

    def get(self, sku: str) -> int | None:
        return self.rows.get(sku)

    def save(self, sku: str, quantity: int) -> None:
        self.rows[sku] = quantity


class NotEnoughStock(Exception):
    pass


class StockService:
    """Business rules. Knows nothing about HTTP."""

    def __init__(self, repository: StockRepository):
        self.repository = repository

    def take(self, sku: str, quantity: int) -> int:
        if quantity < 1:
            raise ValueError("The quantity must be positive.")
        current = self.repository.get(sku) or 0
        if quantity > current:
            raise NotEnoughStock(f"Only {current} left.")
        self.repository.save(sku, current - quantity)
        return current - quantity


repository = StockRepository()


def get_service() -> StockService:
    return StockService(repository)


@app.post("/stock/{sku}/take")
def take_stock(
    sku: str,
    quantity: Annotated[int, Query(ge=1)],
    service: Annotated[StockService, Depends(get_service)],
):
    try:
        return {"sku": sku, "left": service.take(sku, quantity)}
    except NotEnoughStock as error:
        raise HTTPException(409, str(error)) from error
```

Run the example in one terminal:

```bash
python -m uvicorn service_layer:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=3"
curl -i -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=3"
curl -i -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=-3"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","left":2}

409 application/json
{"detail":"Only 2 left."}

422 application/json
{"detail":[{"type":"greater_than_equal","loc":["query","quantity"],"msg":"Input should be greater than or equal to 1","input":"-3","ctx":{"ge":1}}]}
```

The negative quantity stops at the route, with 422, and the service checks it again, because a caller that is not a route could send it. The rule that prevents negative stock can be tested by creating a `StockService` with a repository, without any server. The same service could be used by a command or a scheduled task.

## Common errors

Raising HTTPException in the service: it becomes tied to the web. A repository that decides who can buy: rules get spread out. Three layers for an application with two simple routes: the division has a cost, so make it when there are rules to protect.

## Safety

Put rules that protect data in the service, not only in the route. Another route, or a task, that uses the same service then gets the same protection.

## Guided activity

Work in the folder `inventory-service/steps/m03/start/inventory`, which you created in the activity of the routers lesson. Run the application with this command, and restart it after each change:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Finish the division of your project: move the rules for product not found and repeated SKU to a `ProductService`, and let the routes translate its exceptions to 404 and 409. The reference solution looks like this:

```text
solution/inventory/
  main.py          application, lifespan and routers
  products.py      routes of /products
  dependencies.py  what the routes ask for
  service.py       rules
  repository.py    data
  models.py        Pydantic models
  settings.py      environment variables
```

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl "http://127.0.0.1:8000/products?limit=1&offset=1"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m03/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m03/requests/new-product.json"
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

The responses, in order:

```text
200 application/json
[{"sku":"LMP-001","name":"Desk lamp","quantity":15}]

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":40}

409 application/json
{"detail":"This SKU already exists."}

404 application/json
{"detail":"Product not found."}
```

## Summary

Routes speak HTTP, services keep the rules and repositories keep the data.

## Navigation

[Guide](../../../README.md) · [Previous: Lifespan: Startup and Shutdown](../lifespan/README.md)
