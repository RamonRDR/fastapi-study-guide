# Path Parameters and Type Conversion

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Declare typed path parameters and observe automatic conversion and validation

## Prerequisites

[Path Operations and HTTP Methods](../path-operations/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A path parameter is a variable part of the path, written between braces. The function receives it in an argument with the same name.

The type hint decides what happens to the text in the URL. With `int`, FastAPI converts it to a number before calling your function. If the conversion is impossible, the function does not run and the client receives 422 with the reason.

An `Enum` limits the parameter to a list of values, which also appear in the documentation. The `:path` converter accepts slashes, for values such as a file name with folders.

## Examples

The three routes show a number, a fixed list of options and a value with slashes.

The example is the file `inventory-service/steps/m01/examples/path_parameters.py`:

```python
from enum import Enum

from fastapi import FastAPI

app = FastAPI(title="Path parameters")


class Category(str, Enum):
    cables = "cables"
    lighting = "lighting"


@app.get("/products/{product_id}")
def read_product(product_id: int):
    return {"productId": product_id, "next": product_id + 1}


@app.get("/categories/{category}")
def read_category(category: Category):
    return {"category": category, "isLighting": category is Category.lighting}


@app.get("/files/{file_path:path}")
def read_file_name(file_path: str):
    return {"filePath": file_path}
```

Run the example in one terminal:

```bash
python -m uvicorn path_parameters:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products/7
curl -i http://127.0.0.1:8000/products/abc
curl http://127.0.0.1:8000/categories/lighting
curl -i http://127.0.0.1:8000/categories/food
curl http://127.0.0.1:8000/files/manuals/lamp.pdf
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"productId":7,"next":8}

422 application/json
{"detail":[{"type":"int_parsing","loc":["path","product_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}

200 application/json
{"category":"lighting","isLighting":true}

422 application/json
{"detail":[{"type":"enum","loc":["path","category"],"msg":"Input should be 'cables' or 'lighting'","input":"food","ctx":{"expected":"'cables' or 'lighting'"}}]}

200 application/json
{"filePath":"manuals/lamp.pdf"}
```

The value 7 arrived as an integer, because the code could add 1 to it. In the 422 answers, `loc` says where the problem is, `msg` explains it and `input` repeats what was sent.

## Common errors

Different names in the path and in the function: FastAPI treats the argument as a query parameter, and the path value is lost. No type hint: the value stays text, so adding 1 fails. Expecting 404 for abc: the path matched, and the value was invalid.

## Safety

A value with slashes may contain parts such as two dots. This example only returns the text; never open a file with a path that came from the client without checking it.

## Guided activity

Work in the file `inventory-service/steps/m01/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Add GET /products/{sku}, with `sku: str`, which returns `products[sku]`. Request CBL-001. Then request ZZZ-999, read the KeyError in the server terminal and think about which status the client should have received. You will fix it later in this module.

## Summary

Braces in the path, the same name in the function and a type hint: FastAPI converts the value or answers 422.

## Navigation

[Guide](../../../README.md) · [Previous: Path Operations and HTTP Methods](../path-operations/README.md) · [Next: Query Parameters, Defaults and Optional Values](../query-parameters/README.md)
