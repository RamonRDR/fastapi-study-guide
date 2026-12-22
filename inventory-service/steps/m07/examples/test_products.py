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
