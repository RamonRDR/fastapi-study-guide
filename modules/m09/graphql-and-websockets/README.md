# GraphQL and WebSockets in Brief

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare REST with GraphQL and WebSockets and recognize when each one fits

## Prerequisites

[Deprecation and Sunset](../deprecation/README.md), with the environment active and the terminal in the repository folder.

## Concepts

REST has many addresses, and the server decides the format of each answer. It works with the caches, the statuses and the tools of HTTP. It is the best start for most APIs.

GraphQL has one address, and the client writes which fields it wants. It fits when many different screens need different parts of related data. The cost: cache by address does not work, a query may be very heavy, and the permission must be checked on each field. A query looks like this:

```text
query {
  product(sku: "CBL-001") {
    name
    quantity
  }
}
```

A WebSocket is a connection that stays open, and both sides send messages at any time. It fits conversations, games and live panels. The cost: connections occupy the server, and you must handle reconnection. If only the server sends, server-sent events are simpler.

## Examples

FastAPI has WebSockets, and `TestClient` can talk to them:

The example is the file `inventory-service/steps/m09/examples/test_stock_socket.py`:

```python
import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect
from stock_socket import app

client = TestClient(app)


def test_rest_needs_one_request_for_each_answer():
    assert client.get("/stock/CBL-001").json() == {"sku": "CBL-001", "quantity": 120}


def test_socket_keeps_the_conversation_open():
    with client.websocket_connect("/stock/CBL-001/changes") as socket:
        socket.send_json({"change": -2})
        assert socket.receive_json() == {"sku": "CBL-001", "quantity": 118}
        socket.send_json({"change": 5})
        assert socket.receive_json() == {"sku": "CBL-001", "quantity": 123}


def test_unknown_product_is_refused():
    with pytest.raises(WebSocketDisconnect) as closed, client.websocket_connect("/stock/XXX-999/changes"):
        pass
    assert closed.value.code == 1008


def test_sockets_are_not_in_openapi():
    assert list(app.openapi()["paths"]) == ["/stock/{sku}"]
```

`inventory-service/steps/m09/examples/stock_socket.py`:

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, WebSocketException, status

app = FastAPI(title="Stock by WebSocket")
stock = {"CBL-001": 120}


@app.get("/stock/{sku}")
def read_stock(sku: str):
    return {"sku": sku, "quantity": stock.get(sku, 0)}


@app.websocket("/stock/{sku}/changes")
async def follow_stock(socket: WebSocket, sku: str):
    if sku not in stock:
        raise WebSocketException(status.WS_1008_POLICY_VIOLATION, "Unknown product.")
    await socket.accept()
    try:
        while True:
            change = await socket.receive_json()
            stock[sku] += int(change["change"])
            await socket.send_json({"sku": sku, "quantity": stock[sku]})
    except WebSocketDisconnect:
        pass  # The client closed the connection.
```

Run these commands in this order. Each one is followed by its output:

```bash
python -m pytest -q inventory-service/steps/m09/examples/test_stock_socket.py
```

```text
.... [100%]
4 passed
```

## Expected results

With REST, each question had one answer. In the socket, two messages used the same connection. The unknown product was refused with the code 1008. The last test shows that OpenAPI does not describe WebSockets: document the messages in another place.

## Common errors

Choosing GraphQL because it is modern: start with the needs of the client. Using a WebSocket to ask something once: a GET is enough. Keeping the list of connections in memory with several workers: each process knows only its own.

## Safety

CORS does not protect WebSockets: check the header `Origin` and the identity before `accept`. In GraphQL, limit the depth and the cost of the queries. This guide does not install a GraphQL library, and the uvicorn of this lock needs the package `websockets` to serve WebSockets outside the tests.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

For each case, write whether you would use REST, GraphQL, a WebSocket or server-sent events, and why: a public catalog, a chat between employees, a panel that shows the stock live, an application with ten different screens of the same data. Then compare your service with the reference below.

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl -i http://127.0.0.1:8000/products/CBL-001
curl http://127.0.0.1:8000/v2/products/CBL-001
curl -i http://127.0.0.1:8000/v2/products/XXX-999
curl http://127.0.0.1:8000/contract-summary
```

The responses, in order:

```text
200 application/json
deprecation: @1896048000
sunset: Wed, 31 Jul 2030 00:00:00 GMT
link: </v2/products>; rel="successor-version"
{"sku":"CBL-001","name":"USB-C cable 1 m","price":12.9}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290}

404 application/json
{"detail":"Product not found."}

200 application/json
{"GET /health":"health","GET /products":"list_products_v1 (deprecated)","GET /products/{sku}":"read_product_v1 (deprecated)","GET /v2/products":"list_products","GET /v2/products/{sku}":"read_product"}
```

## Summary

REST by default, GraphQL for very different reads, WebSocket for conversations in both directions.

## Navigation

[Guide](../../../README.md) · [Previous: Deprecation and Sunset](../deprecation/README.md)
