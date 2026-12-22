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
