# Documenting Operations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Add summaries, descriptions, tags, examples and documented error responses

## Prerequisites

[How FastAPI Generates OpenAPI](../openapi-generation/README.md), with the environment active and the terminal in the repository folder.

## Concepts

The types say the format. The text says the meaning: what the operation does, in which unit a value is, when an error happens.

`summary` is a short title, and the docstring is the description, with Markdown. `tags` groups the operations. `description` in `Path`, `Query` and `Field` explains each value, and `examples` shows a realistic one.

`responses` documents the answers that FastAPI cannot guess, such as a 404. It only documents: the code is what must really return that answer in that format.

## Examples

The product route is documented, and `/documented` shows a part of the result:

The example is the file `inventory-service/steps/m09/examples/documenting.py`:

```python
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Documenting operations", openapi_tags=[{"name": "products", "description": "The catalog."}])


class ProductOut(BaseModel):
    model_config = ConfigDict(json_schema_extra={"examples": [{"sku": "CBL-001", "name": "USB-C cable 1 m"}]})
    sku: str = Field(description="Three letters, a hyphen and three digits.")
    name: str


class ErrorOut(BaseModel):
    detail: str


Sku = Annotated[str, Path(description="The product code.", examples=["CBL-001"])]


@app.get("/products/{sku}", tags=["products"], summary="Read one product", response_description="The product.",
         responses={404: {"model": ErrorOut, "description": "There is no product with this SKU."}})
def read_product(sku: Sku) -> ProductOut:
    """Read the public data of a product.

    The supplier cost is **not** part of the answer.
    """
    if sku != "CBL-001":
        raise HTTPException(404, "Product not found.")
    return ProductOut(sku=sku, name="USB-C cable 1 m")


@app.get("/documented", include_in_schema=False)
def documented():
    operation = app.openapi()["paths"]["/products/{sku}"]["get"]
    return {"tags": operation["tags"], "summary": operation["summary"], "description": operation["description"],
            "responses": {status: answer["description"] for status, answer in operation["responses"].items()}}
```

Run the example in one terminal:

```bash
python -m uvicorn documenting:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/XXX-999
curl http://127.0.0.1:8000/documented
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m"}

404 application/json
{"detail":"Product not found."}

200 application/json
{"tags":["products"],"summary":"Read one product","description":"Read the public data of a product.\n\nThe supplier cost is **not** part of the answer.","responses":{"200":"The product.","404":"There is no product with this SKU.","422":"Validation Error"}}
```

The document now has a title, a description, a group and the meaning of each status. The real 404 has the format of `ErrorOut`, which was the one promised.

## Common errors

Repeating the name of the function as the text: it adds nothing. Documenting a 404 that the code never returns, or the opposite: test the two together. An example that does not pass the validation: copy one that works.

## Safety

Descriptions and examples are public: do not write internal names, real data, keys or problems not yet corrected. A docstring appears in the document; comments with `#` do not.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

In `main.py`, give each route a summary and a tag, describe the SKU with an example, and document the 404 with a model. Open `/docs` and read it as if you were seeing the API for the first time.

## Summary

Document the meaning, the units and the errors, and keep the promise in the code.

## Navigation

[Guide](../../../README.md) · [Previous: How FastAPI Generates OpenAPI](../openapi-generation/README.md) · [Next: Customizing the OpenAPI Document](../customizing-openapi/README.md)
