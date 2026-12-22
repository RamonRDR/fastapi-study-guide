# Fixtures, Factories and Fictional Data

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build reusable fixtures and factories that create fictional data

## Prerequisites

[Testing Authentication and Authorization](../testing-auth/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A fixture prepares something that tests need. A test asks for it by writing its name as a parameter, and pytest creates it. What comes after `yield` runs at the end and cleans up. A fixture may ask for another.

By default, each test receives a new one. `scope="module"` creates only one for the file, which is good for something expensive that does not change.

A factory is a function that creates valid data, and the test changes only what matters to it. In this way the test says what it is about, and a new required field is corrected in a single place.

## Examples

The factories `make_item` and `make_order` create fictional orders:

The example is the file `inventory-service/steps/m07/examples/test_orders.py`:

```python
from itertools import count

import pytest
from fastapi.testclient import TestClient
from orders_app import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client


@pytest.fixture
def make_item():
    numbers = count(1)

    def make(**changes):
        return {"sku": f"TST-{next(numbers):03}", "quantity": 1, "unit_price_cents": 1000} | changes

    return make


@pytest.fixture
def make_order(make_item):
    def make(**changes):
        return {"customer": "Fictional Store", "items": [make_item()]} | changes

    return make


def test_total(client, make_order, make_item):
    order = make_order(items=[make_item(quantity=3), make_item(unit_price_cents=250)])
    assert client.post("/order-totals", json=order).json() == {"total_cents": 3250}


def test_items_have_different_skus(make_item):
    assert [make_item()["sku"], make_item()["sku"]] == ["TST-001", "TST-002"]


@pytest.mark.parametrize("changes", [{"customer": ""}, {"items": []}])
def test_invalid_order(client, make_order, changes):
    assert client.post("/order-totals", json=make_order(**changes)).status_code == 422
```

`inventory-service/steps/m07/examples/orders_app.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Orders")


class Item(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    quantity: int = Field(ge=1)
    unit_price_cents: int = Field(ge=0)


class Order(BaseModel):
    customer: str = Field(min_length=1)
    items: list[Item] = Field(min_length=1)


@app.post("/order-totals")
def total(order: Order):
    return {"total_cents": sum(item.quantity * item.unit_price_cents for item in order.items)}
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_orders.py
```

```text
.... [100%]
4 passed
```

## Expected results

In the first test, only the quantity and the price of 250 appear, because they are what explains the total: 3 × 1000 + 250. The numbering starts again in each test, so the SKUs are always the same.

## Common errors

A fixture that creates ten objects for all tests: nobody knows which one matters. Random values without need: a failure cannot be repeated; use a counter. Data copied from production: it carries personal information; invent it.

## Safety

A fixture with a larger scope is shared, so a test that changes it affects the next ones. Use it only for things that do not change.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Move `engine`, `client` and `bearer` to a file `conftest.py` in the start folder: pytest gives them to all the files, without an import. Add a factory `make_product` that saves a product in the test database, and use it to shorten your tests.

## Summary

Fixtures prepare and clean; factories create valid data and show only what matters.

## Navigation

[Guide](../../../README.md) · [Previous: Testing Authentication and Authorization](../testing-auth/README.md) · [Next: Contract and Regression Tests](../contract-regression-tests/README.md)
