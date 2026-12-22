# Route Order, Conflicts and Method Semantics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Order routes to avoid conflicts and keep the HTTP semantics of each method

## Prerequisites

[Reading Headers and Cookies](../headers-and-cookies/README.md), with the environment active and the terminal in the repository folder.

## Concepts

FastAPI tries the routes in the order in which you declared them, and the first one that matches answers. A path such as /products/{sku} also matches /products/latest, because latest is valid text for `sku`. So fixed paths come before variable ones.

Methods also have shared rules. GET is safe: it does not change data. GET, PUT and DELETE are idempotent: repeating the same request leaves the server in the same state as sending it once. POST has no such guarantee.

This matters when the network fails. A client that did not receive the answer can repeat a PUT without fear; repeating a POST may create a duplicate or add twice.

## Examples

The same conflict in the wrong and in the right order, plus a PUT and a POST to repeat:

The example is the file `inventory-service/steps/m01/examples/route_order_and_methods.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Route order")
stock = {"CBL-001": 120}


# Wrong order: the first route also matches /drafts/latest.
@app.get("/drafts/{name}")
def read_draft(name: str):
    return {"route": "read_draft", "name": name}


@app.get("/drafts/latest")
def latest_draft():
    return {"route": "latest_draft"}


# Right order: the fixed path comes first.
@app.get("/products/latest")
def latest_product():
    return {"route": "latest_product"}


@app.get("/products/{sku}")
def read_product(sku: str):
    return {"route": "read_product", "sku": sku}


@app.put("/stock/{sku}")
def set_stock(sku: str, quantity: int):
    stock[sku] = quantity
    return {"sku": sku, "quantity": stock[sku]}


@app.post("/stock/{sku}/arrivals")
def add_arrival(sku: str, quantity: int):
    stock[sku] = stock.get(sku, 0) + quantity
    return {"sku": sku, "quantity": stock[sku]}
```

Run the example in one terminal:

```bash
python -m uvicorn route_order_and_methods:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/drafts/latest
curl http://127.0.0.1:8000/products/latest
curl http://127.0.0.1:8000/products/CBL-001
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=50"
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=50"
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/arrivals?quantity=50"
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/arrivals?quantity=50"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"route":"read_draft","name":"latest"}

200 application/json
{"route":"latest_product"}

200 application/json
{"route":"read_product","sku":"CBL-001"}

200 application/json
{"sku":"CBL-001","quantity":50}

200 application/json
{"sku":"CBL-001","quantity":50}

200 application/json
{"sku":"CBL-001","quantity":100}

200 application/json
{"sku":"CBL-001","quantity":150}
```

For /drafts/latest, `read_draft` answered with the name latest, and the correct function never ran. With products, each route got its own request. The repeated PUT ended at 50 both times, while the repeated POST added 50 twice.

## Common errors

The specific route answers 422 or returns another resource: a variable route above it took the request. Thinking that idempotent means the same status: a repeated DELETE may answer 404, and the state is still the same. A PUT that adds instead of replacing: it breaks the promise, so use POST.

## Safety

A route that is hidden by another gives no warning at startup. When a route has its own rules, such as a permission check, test it with a real request to be sure that it is the one that answers.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Add GET /products/cheapest, which returns the product with the lowest price, in the right position. Then make unknown products answer 404 and a repeated SKU in POST /products answer 409, with `raise HTTPException(404, "Product not found.")` and `raise HTTPException(409, "This SKU already exists.")`. The module on errors explains this class in detail.

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl "http://127.0.0.1:8000/products?category=cables"
curl http://127.0.0.1:8000/products/cheapest
curl http://127.0.0.1:8000/products/LMP-001 -H "X-Request-ID: abc-123"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/bad-sku.json"
curl -i -X DELETE http://127.0.0.1:8000/products/CBL-002
curl -i http://127.0.0.1:8000/products/CBL-002
```

The responses, in order:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}]

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","category":"lighting","priceCents":8990,"quantity":15,"requestId":"abc-123"}

201 application/json
{"name":"HDMI cable 2 m","category":"cables","priceCents":2490,"quantity":40,"sku":"CBL-002"}

409 application/json
{"detail":"This SKU already exists."}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["body","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cbl-2","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}}]}

204 application/json

404 application/json
{"detail":"Product not found."}
```

## Summary

Declare fixed paths before variable ones, and keep GET without side effects and PUT and DELETE safe to repeat.

## Navigation

[Guide](../../../README.md) · [Previous: Reading Headers and Cookies](../headers-and-cookies/README.md)
