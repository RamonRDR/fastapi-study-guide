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
