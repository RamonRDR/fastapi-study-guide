import pytest
from fastapi import HTTPException
from main import Product, app, remaining
from sqlalchemy.orm import Session


@pytest.mark.parametrize(("quantity", "taken", "expected"), [(5, 1, 4), (5, 5, 0)])
def test_remaining(quantity, taken, expected):
    assert remaining(quantity, taken) == expected


def test_remaining_is_never_negative():
    with pytest.raises(HTTPException) as error:
        remaining(5, 6)
    assert error.value.status_code == 409


def test_health_is_public(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_read_product(client, make_product, bearer):
    product = make_product()
    assert client.get("/products/CBL-001", headers=bearer("bruno")).json() == product


@pytest.mark.parametrize(("sku", "expected"), [("XXX-999", 404), ("cable", 422)])
def test_read_refuses(client, bearer, sku, expected):
    assert client.get("/products/" + sku, headers=bearer("bruno")).status_code == expected


def test_exit_is_saved(client, engine, make_product, bearer):
    make_product(quantity=5)
    response = client.post("/products/CBL-001/exits", json={"quantity": 5}, headers=bearer("ana"))
    assert (response.status_code, response.json()["quantity"]) == (200, 0)
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 0


def test_refused_exit_changes_nothing(client, engine, make_product, bearer):
    make_product(quantity=5)
    response = client.post("/products/CBL-001/exits", json={"quantity": 6}, headers=bearer("ana"))
    assert (response.status_code, response.json()) == (409, {"detail": "There is not enough stock."})
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 5


def test_identity_and_permission(client, make_product, bearer):
    make_product()
    path, body = "/products/CBL-001/exits", {"quantity": 1}
    assert client.post(path, json=body).status_code == 401
    assert client.post(path, json=body, headers=bearer("ana", minutes=-1)).status_code == 401
    assert client.post(path, json=body, headers=bearer("bruno")).status_code == 403


def test_contract():
    paths = app.openapi()["paths"]
    assert {path: sorted(operations) for path, operations in paths.items()} == {
        "/health": ["get"], "/products/{sku}": ["get"], "/products/{sku}/exits": ["post"]}
    assert sorted(app.openapi()["components"]["schemas"]["ProductOut"]["required"]) == ["name", "quantity", "sku"]
