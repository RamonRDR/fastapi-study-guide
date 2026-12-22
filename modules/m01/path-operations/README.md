# Path Operations and HTTP Methods

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Declare GET, POST, PUT, PATCH and DELETE path operations with decorators

## Prerequisites

[Calling Your API with curl and Python](../../m00/calling-your-api/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A path operation is the combination of one path and one HTTP method. FastAPI has a decorator for each method: `@app.get`, `@app.post`, `@app.put`, `@app.patch` and `@app.delete`.

Each method carries an intention. GET reads. POST creates something or starts an action. PUT replaces the whole resource. PATCH changes a part of it. DELETE removes it. The framework does not enforce this: your code has to keep the promise.

The same path can have several operations, one per method, each with its own function. The function name is free, but a clear one helps, because it appears in the documentation.

## Examples

This application keeps a stock counter in memory. It needs no request data yet, so you can look only at the methods.

The example is the file `inventory-service/steps/m01/examples/path_operations.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Stock counter")
counter = {"value": 0, "reviewed": False}


@app.get("/counter")
def read_counter():
    return counter


@app.post("/counter/entries")
def add_entry():
    counter["value"] += 1
    return counter


@app.put("/counter")
def replace_counter():
    counter.update({"value": 100, "reviewed": False})
    return counter


@app.patch("/counter")
def mark_reviewed():
    counter["reviewed"] = True
    return counter


@app.delete("/counter")
def reset_counter():
    counter.update({"value": 0, "reviewed": False})
    return counter
```

Run the example in one terminal:

```bash
python -m uvicorn path_operations:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/counter
curl -X POST http://127.0.0.1:8000/counter/entries
curl -X PUT http://127.0.0.1:8000/counter
curl -X PATCH http://127.0.0.1:8000/counter
curl -X DELETE http://127.0.0.1:8000/counter
curl -i -X DELETE http://127.0.0.1:8000/counter/entries
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"value":0,"reviewed":false}

200 application/json
{"value":1,"reviewed":false}

200 application/json
{"value":100,"reviewed":false}

200 application/json
{"value":100,"reviewed":true}

200 application/json
{"value":0,"reviewed":false}

405 application/json
{"detail":"Method Not Allowed"}
```

PUT writes the whole counter, so `reviewed` goes back to false; PATCH changes only `reviewed` and keeps the value. The last request uses a path that exists with a method that nobody declared, and the answer is 405.

## Common errors

Using GET to change data: browsers and caches may repeat a GET without asking. Two functions with the same method and path: only the first one answers. Forgetting the slash at the start of the path: the server starts, but the route never answers and you get 404.

## Safety

State in a Python variable is lost when the server stops, and it is not shared between several server processes. That is fine for practice; persistence comes in a later module.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

First, check that it answers `{"status":"ok"}`:

```bash
curl http://127.0.0.1:8000/health
```

Then add GET /products, which returns the list of values of the `products` dictionary, and test it with curl and in /docs.

## Summary

One decorator per method and path; the method tells the client what to expect, and your code has to respect it.

## Navigation

[Guide](../../../README.md) · [Next: Path Parameters and Type Conversion](../path-parameters/README.md)
