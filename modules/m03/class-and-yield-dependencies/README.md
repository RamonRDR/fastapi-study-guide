# Class Dependencies and Dependencies with yield

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write class dependencies and yield dependencies that release resources

## Prerequisites

[Dependency Injection with Depends](../dependency-injection/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A class also works as a dependency: FastAPI calls it to create the object, and the arguments of `__init__` become parameters of the request. You receive attributes, which the editor completes, instead of dictionary keys.

With `Annotated[ProductFilter, Depends()]`, the type and the dependency are the same, so the name does not need to be repeated.

A function with `yield` has two halves. What comes before runs before the route; the value goes to the route; what comes after releases the resource. With `try` and `finally`, the release happens even if the route fails.

## Examples

A filter class and a resource that opens and closes, with a list that records the order of the events:

The example is the file `inventory-service/steps/m03/examples/class_and_yield_dependencies.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Class and yield dependencies")
events = []


class ProductFilter:
    def __init__(self, category: str | None = None, in_stock: bool = False):
        self.category = category
        self.in_stock = in_stock


# With async, the closing runs right after the response is sent, before the next request.
async def stock_file():
    events.append("open")
    try:
        yield {"CBL-001": 120}
    finally:
        events.append("close")


@app.get("/products")
def list_products(filters: Annotated[ProductFilter, Depends()]):
    return {"category": filters.category, "inStock": filters.in_stock}


@app.get("/stock/{sku}")
def read_stock(sku: str, stock: Annotated[dict, Depends(stock_file)]):
    events.append("read " + sku)
    return {"sku": sku, "quantity": stock[sku]}


@app.get("/events")
def read_events():
    return events
```

Run the example in one terminal:

```bash
python -m uvicorn class_and_yield_dependencies:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl "http://127.0.0.1:8000/products?category=cables&in_stock=true"
curl http://127.0.0.1:8000/stock/CBL-001
curl -i http://127.0.0.1:8000/stock/ZZZ-999
curl http://127.0.0.1:8000/events
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"category":"cables","inStock":true}

200 application/json
{"sku":"CBL-001","quantity":120}

500 text/plain
Internal Server Error

200 application/json
["open","read CBL-001","close","open","read ZZZ-999","close"]
```

The list of events shows open, read and close for the request that worked and also for the one that failed with 500. That is the guarantee you want for files and database sessions.

## Common errors

Leaving out `finally`: when the route fails, the cleanup is skipped. Using `yield` twice: a dependency delivers only one value. Swallowing the exception in an `except` without raising it again: the failure disappears from the log.

## Safety

A resource that is not released becomes a problem only under load, when connections run out. Always open and close in the same dependency.

## Guided activity

Work in the file `inventory-service/steps/m03/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Turn `page_options` into a class `Page`, with the attributes `limit` and `offset`, and use `Annotated[Page, Depends()]` in the route.

## Summary

Classes group parameters; `yield` with `finally` opens before and always closes after.

## Navigation

[Guide](../../../README.md) · [Previous: Dependency Injection with Depends](../dependency-injection/README.md) · [Next: Sub-dependencies, Caching and Annotated Aliases](../sub-dependencies/README.md)
