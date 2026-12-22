# Custom Exception Handlers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Register handlers that turn domain exceptions into consistent responses

## Prerequisites

[Raising HTTPException](../http-exception/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Business code should raise its own exceptions, which describe the problem and do not mention HTTP. An exception handler translates them into a response, in one place.

`@app.exception_handler(InventoryError)` registers the translation for that class and for its subclasses. Each subclass here carries the status that fits it.

FastAPI chooses the handler of the closest class. If there is one for `NotEnoughStock` and one for `InventoryError`, the more specific one wins.

## Examples

The function `take` does not know about HTTP, and the route has no `try`:

The example is the file `inventory-service/steps/m04/examples/exception_handlers.py`:

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Exception handlers")


class InventoryError(Exception):
    status_code = 400


class ProductNotFound(InventoryError):
    status_code = 404


class NotEnoughStock(InventoryError):
    status_code = 409


@app.exception_handler(InventoryError)
async def inventory_error(request: Request, exc: InventoryError):
    return JSONResponse({"error": type(exc).__name__, "message": str(exc)}, status_code=exc.status_code)


def take(sku: str, quantity: int) -> int:
    if quantity < 1:
        raise InventoryError("The quantity must be positive.")
    stock = {"CBL-001": 5}
    if sku not in stock:
        raise ProductNotFound(f"No product has the SKU {sku}.")
    if quantity > stock[sku]:
        raise NotEnoughStock(f"Only {stock[sku]} left.")
    return stock[sku] - quantity


@app.post("/products/{sku}/take")
def take_product(sku: str, quantity: int):
    return {"left": take(sku, quantity)}
```

Run the example in one terminal:

```bash
python -m uvicorn exception_handlers:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=2"
curl -i -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=9"
curl -i -X POST "http://127.0.0.1:8000/products/ZZZ-999/take?quantity=1"
curl -i -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=-2"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"left":3}

409 application/json
{"error":"NotEnoughStock","message":"Only 5 left."}

404 application/json
{"error":"ProductNotFound","message":"No product has the SKU ZZZ-999."}

400 application/json
{"error":"InventoryError","message":"The quantity must be positive."}
```

The three failures came from different exceptions and left with the same format, through a single handler. The negative quantity used the base class and its status, 400.

## Common errors

Repeating `try` and `except` in every route: that is what the handler is for. Forgetting to return a response in the handler: the client receives 500. An exception that leaves a task that runs after the response: the client has already received the answer, and no handler can change it.

## Safety

`str(exc)` goes to the client, so the message of these exceptions is public text. Exceptions from libraries may contain paths and queries: never send their text.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Create `InventoryError`, `ProductNotFound` and `DuplicateSku`, and one handler for the base class. Replace the two `HTTPException` of the previous lesson and confirm that the statuses remain the same.

## Summary

Your code raises exceptions of the domain, and one handler turns them into HTTP.

## Navigation

[Guide](../../../README.md) · [Previous: Raising HTTPException](../http-exception/README.md) · [Next: A Consistent Error Contract](../error-contract/README.md)
