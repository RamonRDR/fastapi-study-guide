"""Fixed tests of the project. Change main.py, not this file."""
import main
import pytest
from fastapi.testclient import TestClient

VALID = {"sku": "LMP-001", "name": "Desk lamp", "quantity": 5}


@pytest.fixture
def client():
    main.products.pop("LMP-001", None)
    return TestClient(main.app, raise_server_exceptions=False)


def check(response, status, code):
    assert response.status_code == status
    assert response.headers["content-type"] == "application/problem+json"
    body = response.json()
    assert set(body) == {"type", "title", "status", "detail", "code", "errors"}
    assert (body["status"], body["code"]) == (status, code)
    return body


def test_valid_product_is_still_accepted(client):
    assert client.post("/products", json=VALID).status_code == 201
    assert client.get("/products/LMP-001").json() == VALID


def test_spaces_around_the_name_are_removed(client):
    assert client.post("/products", json={**VALID, "name": "  Desk lamp "}).json()["name"] == "Desk lamp"


@pytest.mark.parametrize(("change", "field", "code"), [
    ({"sku": "lamp"}, "body.sku", "string_pattern_mismatch"),
    ({"name": "   "}, "body.name", "string_too_short"),
    ({"quantity": "5"}, "body.quantity", "int_type"),
    ({"quantity": -1}, "body.quantity", "greater_than_equal"),
    ({"colour": "red"}, "body.colour", "extra_forbidden"),
])
def test_invalid_field_is_named(client, change, field, code):
    body = check(client.post("/products", json={**VALID, **change}), 422, "invalid_data")
    assert body["errors"] == [{"field": field, "code": code}]


def test_refused_value_is_not_repeated(client):
    response = client.post("/products", json={**VALID, "name": "private-text " * 20})
    check(response, 422, "invalid_data")
    assert "private-text" not in response.text


def test_business_errors(client):
    check(client.get("/products/XXX-999"), 404, "product_not_found")
    check(client.post("/products", json={**VALID, "sku": "CBL-001"}), 409, "duplicate_sku")


def test_errors_of_the_framework_have_the_same_format(client):
    check(client.get("/unknown"), 404, "not_found")
    response = client.delete("/products/CBL-001")
    check(response, 405, "method_not_allowed")
    assert response.headers["allow"] == "GET"


def test_unexpected_error_hides_the_details(client):
    response = client.get("/reports/stock-value")
    check(response, 500, "unexpected_error")
    assert "cost_cents" not in response.text


def test_errors_are_documented(client):
    paths = client.get("/openapi.json").json()["paths"]
    read, create = paths["/products/{sku}"]["get"]["responses"], paths["/products"]["post"]["responses"]
    assert {"404", "422", "500"} <= set(read)
    assert {"409", "422", "500"} <= set(create)
    errors = [response["content"] for responses in (read, create)
              for status, response in responses.items() if int(status) >= 400]
    # One model, with the media type that the client really receives.
    assert all(set(content) == {"application/problem+json"} for content in errors)
    assert len({content["application/problem+json"]["schema"]["$ref"] for content in errors}) == 1
