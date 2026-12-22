import pytest
from fastapi.testclient import TestClient
from reorder_app import app, quantity_to_order

client = TestClient(app)


# Unit level: many cases of the rule, without HTTP.
@pytest.mark.parametrize(("quantity", "minimum", "expected"), [(50, 30, 0), (30, 30, 0), (29, 30, 10), (5, 30, 30)])
def test_rule(quantity, minimum, expected):
    assert quantity_to_order(quantity, minimum, pack_size=10) == expected


# API level: one success and one refusal, to check the wiring and the validation.
def test_endpoint():
    response = client.get("/reorder", params={"quantity": 5, "minimum": 30})
    assert (response.status_code, response.json()) == (200, {"quantity_to_order": 30})


def test_negative_quantity_is_refused():
    assert client.get("/reorder", params={"quantity": -1, "minimum": 30}).status_code == 422


# Contract level: the names and types that clients depend on.
def test_contract():
    schema = client.get("/openapi.json").json()["components"]["schemas"]["ReorderOut"]
    assert schema["required"] == ["quantity_to_order"]
    assert schema["properties"]["quantity_to_order"]["type"] == "integer"
