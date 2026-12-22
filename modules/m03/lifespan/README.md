# Lifespan: Startup and Shutdown

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Open and close shared resources with the lifespan context manager

## Prerequisites

[Settings and Environment Variables](../settings/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Some resources are created once and used by all requests: a connection pool, a loaded file, a client for another API. Creating them on each request would be slow; creating them when the file is imported makes tests and tools pay for it too.

The `lifespan` is an asynchronous context manager. What comes before `yield` runs once, before the first request; what comes after runs when the server stops.

`app.state` keeps what was created. The routes reach it through `request.app.state`, preferably inside a dependency.

## Examples

The products are loaded at startup and released at shutdown:

The example is the file `inventory-service/steps/m03/examples/lifespan.py`:

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("startup: loading products")
    app.state.products = {"CBL-001": 120}
    yield
    app.state.products.clear()
    print("shutdown: products released")


app = FastAPI(title="Lifespan", lifespan=lifespan)


@app.get("/products/{sku}")
def read_product(sku: str, request: Request):
    return {"sku": sku, "quantity": request.app.state.products.get(sku)}
```

Run the example in one terminal:

```bash
python -m uvicorn lifespan:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","quantity":120}
```

Stop the server with Ctrl+C and look at its terminal. The two messages of the example are around the life of the server:

```text
INFO:     Waiting for application startup.
startup: loading products
INFO:     Application startup complete.
...
INFO:     Waiting for application shutdown.
shutdown: products released
INFO:     Application shutdown complete.
```

## Common errors

Forgetting to pass `lifespan=lifespan` when creating the application: nothing runs and `app.state.products` does not exist. Creating a session or a user in the lifespan and sharing it among requests: that belongs in a dependency with `yield`. Mixing the lifespan with the older `on_event` functions: use only the lifespan.

## Safety

If the startup fails, the service does not start, and that is good: it is better than answering with half of its resources. Do not write connection addresses with passwords in the startup messages.

## Guided activity

Work in the folder `inventory-service/steps/m03/start/inventory`, which you created in the activity of the routers lesson. Run the application with this command, and restart it after each change:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Create a class `ProductRepository`, which receives the products and keeps the dictionary. Build it in the lifespan, store it in `app.state.repository` and write a dependency `get_repository` that returns it.

## Summary

Before `yield`, prepare what everyone shares; after it, release; everything of a single request stays in dependencies.

## Navigation

[Guide](../../../README.md) · [Previous: Settings and Environment Variables](../settings/README.md) · [Next: Separating Routes, Services and Repositories](../service-layer/README.md)
