# Validating Parameters with Path and Query

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Add constraints, aliases and descriptions to parameters with Path and Query

## Prerequisites

[Query Parameters, Defaults and Optional Values](../query-parameters/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A type says that a value is a number; it does not say which numbers make sense. `Path` and `Query` add rules: `ge` and `le` for limits, `min_length` and `max_length` for text, and `pattern` for a regular expression.

The rules go inside `Annotated`, next to the type, and the default value stays outside, after the equals sign. The argument stays an ordinary Python argument.

`alias` changes the public name, which helps when the name is not valid in Python, such as max-price. `description` goes to the documentation. A list type with `Query()` accepts the same parameter several times.

## Examples

A code format in the path, a limited number, an alias and a repeated parameter:

The example is the file `inventory-service/steps/m01/examples/parameter_validation.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI(title="Parameter validation")


@app.get("/products/{sku}")
def read_product(
    sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")],
):
    return {"sku": sku}


@app.get("/products")
def list_products(
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    max_price: Annotated[int | None, Query(alias="max-price", ge=0, description="Price in cents.")] = None,
    tag: Annotated[list[str] | None, Query()] = None,
):
    return {"limit": limit, "maxPrice": max_price, "tags": tag or []}
```

Run the example in one terminal:

```bash
python -m uvicorn parameter_validation:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/cbl-1
curl "http://127.0.0.1:8000/products?limit=5&max-price=2000&tag=new&tag=usb"
curl -i "http://127.0.0.1:8000/products?limit=500"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001"}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["path","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cbl-1","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}}]}

200 application/json
{"limit":5,"maxPrice":2000,"tags":["new","usb"]}

422 application/json
{"detail":[{"type":"less_than_equal","loc":["query","limit"],"msg":"Input should be less than or equal to 50","input":"500","ctx":{"le":50}}]}
```

The invalid SKU and the limit of 500 were refused before the function ran. The error contains the rule that failed, in `ctx`. The parameter `tag`, sent twice, arrived as a list.

## Common errors

Forgetting `Query()` in a list type: FastAPI expects a request body instead of the query. Writing the default inside `Query` when using `Annotated`: FastAPI refuses to start. A pattern without the start and end marks: longer texts that contain the format are accepted.

## Safety

Always limit how many items a client can ask for: without a maximum, one request can ask for everything. Format validation does not say that the client may see the product; that is authorization, in another module.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Limit `limit` to values from 1 to 50 and apply the SKU pattern to GET /products/{sku}. Because more routes will use it, create an alias, `Sku = Annotated[str, Path(...)]`, and use it as the type of the argument.

## Summary

Put the rules in `Annotated` with `Path` or `Query`, and invalid values never reach your function.

## Navigation

[Guide](../../../README.md) · [Previous: Query Parameters, Defaults and Optional Values](../query-parameters/README.md) · [Next: Receiving a Request Body](../request-body-basics/README.md)
