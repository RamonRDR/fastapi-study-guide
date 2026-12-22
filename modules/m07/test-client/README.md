# Testing with TestClient

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write endpoint tests with TestClient that check status, headers and JSON

## Prerequisites

[A Testing Strategy for APIs](../testing-strategy/README.md), with the environment active and the terminal in the repository folder.

## Concepts

`TestClient` calls the application inside the same process. There is no port and no network, but the request passes through the real routing, validation and serialization. It uses the library httpx2.

The methods have the names of HTTP: `client.get`, `client.post`. `params` sends the query, `json` the body, and `headers` the headers. The answer has `status_code`, `headers` and `json()`.

Check the three parts that matter: the status, the headers that clients use and the body. Compare the complete body when it is small, because this also finds a field that should not be there.

## Examples

The tests of an application that reads and creates products:

The example is the file `inventory-service/steps/m07/examples/test_products.py`:

```python
from fastapi.testclient import TestClient
from products_app import app

client = TestClient(app)


def test_read_product():
    response = client.get("/products/CBL-001")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"sku": "CBL-001", "name": "USB-C cable 1 m"}


def test_unknown_product():
    response = client.get("/products/XXX-999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found."}


def test_create_product():
    response = client.post("/products", json={"sku": "LMP-001", "name": "Desk lamp"})
    assert response.status_code == 201
    assert response.headers["location"] == "/products/LMP-001"
    assert client.get(response.headers["location"]).json()["name"] == "Desk lamp"


def test_invalid_sku_points_to_the_field():
    response = client.post("/products", json={"sku": "lamp", "name": "Desk lamp"})
    assert response.status_code == 422
    assert [error["loc"] for error in response.json()["detail"]] == [["body", "sku"]]
```

`inventory-service/steps/m07/examples/products_app.py`:

```python
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Products")
products = {"CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m"}}


class Product(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    name: str = Field(min_length=1, max_length=80)


@app.get("/products/{sku}")
def read_product(sku: str) -> Product:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return Product(**products[sku])


@app.post("/products", status_code=201)
def create_product(product: Product, response: Response) -> Product:
    if product.sku in products:
        raise HTTPException(409, "This SKU already exists.")
    products[product.sku] = product.model_dump()
    response.headers["Location"] = f"/products/{product.sku}"
    return product
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_products.py
```

```text
.... [100%]
4 passed
```

## Expected results

The four tests cover a success, a 404, a creation with its `Location` and an invalid body. The last one checks where the error is, and not the text of the message, which may change with a new version of Pydantic.

## Common errors

Checking only the status: a wrong body passes. A test that depends on another having run before: each one must work alone; the lesson about databases shows how to start clean. Expecting an exception instead of a 500: `TestClient` raises the exceptions of the server; `raise_server_exceptions=False` returns the 500.

## Safety

`TestClient` checks your code, not the network: HTTPS, the proxy and CORS in a browser remain outside. Never point tests with write operations at a real address.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Test GET /health and the validation of GET /products/{sku}. An SKU in the wrong format without a token answers 401, because the identity is checked first; confirm it. Run the tests, then change an expected value and read how pytest shows the difference.

## Summary

TestClient sends real requests inside the process; check status, headers and body.

## Navigation

[Guide](../../../README.md) · [Previous: A Testing Strategy for APIs](../testing-strategy/README.md) · [Next: Dependency Overrides](../dependency-overrides/README.md)
