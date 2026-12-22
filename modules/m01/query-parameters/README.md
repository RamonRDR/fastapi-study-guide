# Query Parameters, Defaults and Optional Values

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Declare required, optional and defaulted query parameters

## Prerequisites

[Path Parameters and Type Conversion](../path-parameters/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Query parameters come after the question mark in the URL, as name=value pairs joined by the ampersand. They usually filter, sort or limit a result.

A function argument that is not in the path becomes a query parameter. Without a default value it is required. With a default value it is optional, and the function receives the default when the client sends nothing.

The type `bool | None` with the default None lets you tell three cases apart: true, false and not informed. For booleans, FastAPI accepts texts such as true, yes, on and 1.

## Examples

One route with a required, a default and an optional parameter:

The example is the file `inventory-service/steps/m01/examples/query_parameters.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Query parameters")


@app.get("/products")
def list_products(category: str, limit: int = 10, in_stock: bool | None = None):
    return {"category": category, "limit": limit, "inStock": in_stock}
```

Run the example in one terminal:

```bash
python -m uvicorn query_parameters:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl "http://127.0.0.1:8000/products?category=cables"
curl "http://127.0.0.1:8000/products?category=cables&limit=5&in_stock=yes"
curl -i http://127.0.0.1:8000/products
curl -i "http://127.0.0.1:8000/products?category=cables&limit=five"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"category":"cables","limit":10,"inStock":null}

200 application/json
{"category":"cables","limit":5,"inStock":true}

422 application/json
{"detail":[{"type":"missing","loc":["query","category"],"msg":"Field required","input":null}]}

422 application/json
{"detail":[{"type":"int_parsing","loc":["query","limit"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"five"}]}
```

In the first answer, `limit` has its default and `inStock` is null, because nothing was sent. In the second, the text yes became true. A missing required parameter and an invalid number both give 422, with different `type` values.

## Common errors

URL without quotes in the terminal: the shell interprets the ampersand and cuts the command. Writing `limit: int | None` without a default: the parameter accepts null but is still required. Treating None as false: check which of the three cases you received.

## Safety

The whole URL usually ends up in logs and in the browser history. Do not send passwords, tokens or personal data in the query.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Make GET /products accept an optional `category` and a `limit` with the default 10. Filter the list by category only when it was informed, and return at most `limit` items.

## Summary

Arguments outside the path are query parameters, and the default value decides whether they are required.

## Navigation

[Guide](../../../README.md) · [Previous: Path Parameters and Type Conversion](../path-parameters/README.md) · [Next: Validating Parameters with Path and Query](../parameter-validation/README.md)
