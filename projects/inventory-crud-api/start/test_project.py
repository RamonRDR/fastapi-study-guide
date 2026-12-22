"""Fixed tests of the project. Change main.py, not this file."""
import main
import pytest
from fastapi.testclient import TestClient

CABLE = {"sku": "CBL-001", "name": "USB-C cable 1 m", "min_quantity": 30}
LAMP = {"sku": "LMP-001", "name": "Desk lamp"}


@pytest.fixture
def client():
    main.products.clear()
    client = TestClient(main.app)
    for product in (LAMP, CABLE):
        client.post("/products", json=product)
    return client


def test_create_answers_201_with_the_address(client):
    response = client.post("/products", json={"sku": "MSE-001", "name": "Wireless mouse"})
    assert response.status_code == 201
    assert response.headers["location"] == "/products/MSE-001"
    assert response.json() == {"sku": "MSE-001", "name": "Wireless mouse", "quantity": 0, "min_quantity": 0}


def test_duplicate_sku_is_a_conflict(client):
    assert client.post("/products", json={**CABLE, "name": "Other"}).status_code == 409
    assert client.get("/products/CBL-001").json()["name"] == "USB-C cable 1 m"


@pytest.mark.parametrize("data", [{**LAMP, "sku": "lamp"}, {**LAMP, "sku": "LMP-002", "name": ""},
                                  {**LAMP, "sku": "LMP-002", "min_quantity": -1}, {"name": "Without SKU"}])
def test_invalid_product_is_refused(client, data):
    assert client.post("/products", json=data).status_code == 422


def test_list_is_ordered_and_paginated(client):
    assert [p["sku"] for p in client.get("/products").json()] == ["CBL-001", "LMP-001"]
    assert [p["sku"] for p in client.get("/products?limit=1&offset=1").json()] == ["LMP-001"]
    assert client.get("/products?limit=0").status_code == 422


def test_low_stock_shows_only_products_below_the_minimum(client):
    assert [p["sku"] for p in client.get("/products?low_stock=true").json()] == ["CBL-001"]
    client.post("/products/CBL-001/movements", json={"change": 30})
    assert client.get("/products?low_stock=true").json() == []


def test_read_unknown_product(client):
    assert client.get("/products/XXX-999").status_code == 404


def test_patch_changes_only_what_was_sent(client):
    changed = client.patch("/products/CBL-001", json={"min_quantity": 10})
    assert changed.json() == {**CABLE, "quantity": 0, "min_quantity": 10}
    assert client.patch("/products/CBL-001", json={"name": None}).status_code == 422
    assert client.patch("/products/XXX-999", json={"name": "Other"}).status_code == 404


def test_movements_change_the_stock(client):
    assert client.post("/products/CBL-001/movements", json={"change": 5}).json()["quantity"] == 5
    assert client.post("/products/CBL-001/movements", json={"change": -5}).json()["quantity"] == 0


def test_stock_is_never_negative(client):
    client.post("/products/CBL-001/movements", json={"change": 5})
    assert client.post("/products/CBL-001/movements", json={"change": -6}).status_code == 409
    assert client.get("/products/CBL-001").json()["quantity"] == 5
    assert client.post("/products/CBL-001/movements", json={"change": 0}).status_code == 422


def test_delete_only_without_stock(client):
    client.post("/products/CBL-001/movements", json={"change": 1})
    assert client.delete("/products/CBL-001").status_code == 409
    client.post("/products/CBL-001/movements", json={"change": -1})
    assert client.delete("/products/CBL-001").status_code == 204
    assert client.get("/products/CBL-001").status_code == 404
