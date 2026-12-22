# Separate Input and Output Models

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design create, update and read models so that clients never receive internal fields

## Prerequisites

[Field and Model Validators](../validators/README.md), with the environment active and the terminal in the repository folder.

## Concepts

What the client may send is not what the client may read. When creating, there is no id yet; when reading, the id appears and the supplier cost must not.

So each operation gets its own model: `ProductCreate`, `ProductUpdate` and `ProductRead`. A base class holds the common fields, so rules are written only once.

`extra="forbid"` makes the input refuse unknown fields. Without it, Pydantic ignores them silently, and the client thinks that they were accepted.

## Examples

The stored row has a cost that no output model declares:

The example is the file `inventory-service/steps/m02/examples/input_output_models.py`:

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Input and output models")


class ProductBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    price_cents: int = Field(gt=0)


class ProductCreate(ProductBase):
    sku: str


class ProductUpdate(ProductBase):
    pass


class ProductRead(BaseModel):
    id: int
    sku: str
    name: str
    price_cents: int


rows = {}


@app.post("/products", status_code=201)
def create_product(product: ProductCreate) -> ProductRead:
    row = {"id": len(rows) + 1, "supplier_cost_cents": 700, **product.model_dump()}
    rows[row["id"]] = row
    return ProductRead(**row)


@app.put("/products/{product_id}")
def replace_product(product_id: int, product: ProductUpdate) -> ProductRead:
    if product_id not in rows:
        raise HTTPException(404, "Product not found.")
    rows[product_id].update(product.model_dump())
    return ProductRead(**rows[product_id])
```

The request body is in the file `inventory-service/steps/m02/requests/create.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "price_cents": 2490
}
```

The request body is in the file `inventory-service/steps/m02/requests/create-extra.json`:

```json
{
  "sku": "CBL-003",
  "name": "HDMI cable 3 m",
  "price_cents": 2990,
  "id": 99
}
```

The request body is in the file `inventory-service/steps/m02/requests/replace.json`:

```json
{
  "name": "HDMI cable 2 m, black",
  "price_cents": 2590
}
```

Run the example in one terminal:

```bash
python -m uvicorn input_output_models:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/create.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/create-extra.json"
curl -X PUT http://127.0.0.1:8000/products/1 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/replace.json"
curl -i -X PUT http://127.0.0.1:8000/products/9 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/replace.json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
201 application/json
{"id":1,"sku":"CBL-002","name":"HDMI cable 2 m","price_cents":2490}

422 application/json
{"detail":[{"type":"extra_forbidden","loc":["body","id"],"msg":"Extra inputs are not permitted","input":99}]}

200 application/json
{"id":1,"sku":"CBL-002","name":"HDMI cable 2 m, black","price_cents":2590}

404 application/json
{"detail":"Product not found."}
```

The client received an id that it did not choose, and the cost never appeared. The attempt to choose the id was refused with `extra_forbidden`. The PUT kept the id and the SKU, because `ProductUpdate` does not have them. The PUT to a product that does not exist received 404.

## Common errors

One model for everything, with many optional fields: nobody knows what is required in each operation. The read model inheriting from the create model: input rules reach the output, and old data that breaks a new rule stops being readable. Copying the whole body into the stored row without an input model: the client could fill in internal fields.

## Safety

Letting the client fill in fields such as id, owner or cost is a known flaw called mass assignment. A separate input model that lists what is accepted prevents it.

## Guided activity

Work in the file `inventory-service/steps/m02/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Split `NewProduct` into `ProductCreate` and `ProductRead`. The read model must not have `supplier_cost_cents`. Make the create model refuse extra fields and return `ProductRead` in POST /products.

## Summary

One model per intention: what comes in, what changes and what goes out.

## Navigation

[Guide](../../../README.md) · [Previous: Field and Model Validators](../validators/README.md) · [Next: Filtering Output with response_model](../response-model/README.md)
