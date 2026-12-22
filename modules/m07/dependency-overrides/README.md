# Dependency Overrides

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Replace dependencies in tests with dependency_overrides

## Prerequisites

[Testing with TestClient](../test-client/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Some dependencies are bad for tests: an external service is slow and may fail, and the date changes every day. `app.dependency_overrides` is a dictionary that replaces them only in the tests. The key is the original function, and the value is another function.

The application does not change. This is an advantage of receiving things with `Depends` instead of creating them inside the route.

A fake is a small object with the same methods. It may give a fixed answer, fail when asked and remember the calls. With it, you test the failure of the supplier without waiting for a real failure.

## Examples

The quotes application needs a supplier and the date of today. The tests replace both:

The example is the file `inventory-service/steps/m07/examples/test_quotes.py`:

```python
from datetime import date

import pytest
from fastapi.testclient import TestClient
from quotes_app import SupplierUnavailable, app, get_supplier, get_today


class FakeSupplier:
    def __init__(self, cost=None):
        self.cost = cost
        self.asked = []

    def cost_cents(self, sku):
        self.asked.append(sku)
        if self.cost is None:
            raise SupplierUnavailable
        return self.cost


@pytest.fixture
def client():
    app.dependency_overrides[get_today] = lambda: date(2030, 1, 31)
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


def test_quote_uses_the_supplier_cost(client):
    supplier = FakeSupplier(cost=610)
    app.dependency_overrides[get_supplier] = lambda: supplier
    assert client.get("/quotes/CBL-001").json() == {"sku": "CBL-001", "cost_cents": 610, "date": "2030-01-31"}
    assert supplier.asked == ["CBL-001"]


def test_supplier_failure_becomes_503(client):
    app.dependency_overrides[get_supplier] = lambda: FakeSupplier()
    response = client.get("/quotes/CBL-001")
    assert (response.status_code, response.json()) == (503, {"detail": "The supplier is not available."})


def test_overrides_were_removed():
    assert app.dependency_overrides == {}
```

`inventory-service/steps/m07/examples/quotes_app.py`:

```python
from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI(title="Quotes")


class SupplierUnavailable(Exception):
    pass


class SupplierClient:
    def cost_cents(self, sku: str) -> int:
        raise SupplierUnavailable("The real supplier is not available in this practice.")


def get_supplier() -> SupplierClient:
    return SupplierClient()


def get_today() -> date:
    return date.today()


@app.get("/quotes/{sku}")
def quote(sku: str, supplier: Annotated[SupplierClient, Depends(get_supplier)],
          today: Annotated[date, Depends(get_today)]):
    try:
        cost = supplier.cost_cents(sku)
    except SupplierUnavailable:
        raise HTTPException(503, "The supplier is not available.") from None
    return {"sku": sku, "cost_cents": cost, "date": today}
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_quotes.py
```

```text
... [100%]
3 passed
```

## Expected results

The first test received the cost of the fake and a fixed date. The second one simulated the failure and confirmed the 503. The third confirms that nothing was left behind for other tests.

## Common errors

Using the result of the function as the key, `get_supplier()`: use the function without calling it. Forgetting to clean: another file starts to use your fake; the fixture cleans after `yield`, even when the test fails. A fake that does not behave like the real object: keep it small and compare its methods with the real one.

## Safety

Without the replacement, a test could charge a card or send a message. Prefer a real dependency that fails by default in development, as in this example, and never leave an override in the application code.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Replace `get_role` with a function that returns "viewer" and test that an exit answers 403 and that GET /products/cable now answers 422, because the identity passes and the validation appears. These two requests do not reach the database, which is the subject of the next lesson. Clean the overrides with a fixture.

## Summary

Override the dependency by its function, use a small fake, and clean afterwards.

## Navigation

[Guide](../../../README.md) · [Previous: Testing with TestClient](../test-client/README.md) · [Next: Testing with an Isolated Database](../database-tests/README.md)
