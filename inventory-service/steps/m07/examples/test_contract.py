import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from reorder_app import app

client = TestClient(app)
EXPECTED = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", EXPECTED["responses"], ids=lambda case: case["path"])
def test_fixed_responses(case):
    response = client.get(case["path"])
    assert (response.status_code, response.json()) == (case["status"], case["body"])


def summarize(document):
    """Only what clients depend on, so that a new description does not break the test."""
    return {
        "operations": {f"{method.upper()} {path}": {
            "parameters": {p["name"]: [p["required"], p["schema"]["type"]] for p in operation.get("parameters", [])},
            "statuses": sorted(operation["responses"]),
        } for path, operations in document["paths"].items() for method, operation in operations.items()},
        "models": {name: sorted(document["components"]["schemas"][name]["properties"]) for name in ["ReorderOut"]},
    }


def test_openapi_did_not_change():
    assert summarize(client.get("/openapi.json").json()) == EXPECTED["openapi"]
