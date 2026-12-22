# Security Fundamentals for APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify the main API threats and the controls that this module applies

## Prerequisites

[Evolving Data Safely](../../m05/data-evolution/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Three questions protect an API. Who is calling? That is authentication. May this person do this? That is authorization. What leaves in the answer? Only what the client needs.

The most common failures of APIs are simple. An endpoint returns the object of another person because it checks only the id. The answer carries internal fields. A route that changes data was left open. A login accepts unlimited attempts.

Each control of this module answers one of them: password hashes, tokens, the current user, scopes, API keys, security headers, CORS and rate limits. HTTPS protects the path between client and server, and in production it is mandatory.

## Examples

The example has the same order in two routes. The first has the failures; the second corrects them:

The example is the file `inventory-service/steps/m06/examples/security_fundamentals.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Security fundamentals")
orders = {
    1: {"id": 1, "owner": "ana", "item": "USB-C cable", "supplier_cost_cents": 610},
    2: {"id": 2, "owner": "bruno", "item": "Desk lamp", "supplier_cost_cents": 4100},
}


class OrderOut(BaseModel):
    id: int
    item: str


def caller(x_demo_user: Annotated[str, Header()]) -> str:
    # Anyone can write this header. The next lessons replace it with a real identity.
    return x_demo_user


@app.get("/unsafe/orders/{order_id}")
def read_any_order(order_id: int):
    return orders[order_id] if order_id in orders else {}


@app.get("/orders/{order_id}")
def read_own_order(order_id: int, user: Annotated[str, Depends(caller)]) -> OrderOut:
    order = orders.get(order_id)
    if order is None or order["owner"] != user:
        raise HTTPException(404, "Order not found.")
    return OrderOut(**order)
```

Run the example in one terminal:

```bash
python -m uvicorn security_fundamentals:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/unsafe/orders/2
curl -H "X-Demo-User: ana" http://127.0.0.1:8000/orders/1
curl -i -H "X-Demo-User: ana" http://127.0.0.1:8000/orders/2
curl -i http://127.0.0.1:8000/orders/1
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"id":2,"owner":"bruno","item":"Desk lamp","supplier_cost_cents":4100}

200 application/json
{"id":1,"item":"USB-C cable"}

404 application/json
{"detail":"Order not found."}

422 application/json
{"detail":[{"type":"missing","loc":["header","x-demo-user"],"msg":"Field required","input":null}]}
```

The unsafe route gave Bruno's order to anybody and showed the supplier cost. The other one compares the owner, answers 404 for the order of another person and returns only the fields of `OrderOut`. Without the header, the validation refuses the request.

## Common errors

Checking only if the user is logged in: the owner of the object also matters. Hiding the button in the page and leaving the route open: the client is not a protection. Returning 403 for the object of another person when its existence is a secret: 404 says less.

## Safety

`X-Demo-User` is not authentication, because anyone writes any name in it. It is here only to show authorization by owner. Test these failures only in your own application or with permission.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Check that the application answers, and look at what the second answer reveals:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/products
```

Write a list with every route of the file and, for each one, who may call it: anybody, a person who reads, a person who changes, or a machine. This list guides the next activities.

## Summary

Authenticate, authorize each object, and return only what is needed.

## Navigation

[Guide](../../../README.md) · [Next: Password Hashing](../password-hashing/README.md)
