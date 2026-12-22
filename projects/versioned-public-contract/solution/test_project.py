"""Fixed tests of the project. Change main.py, not this file and not contract.json."""
import json
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
CABLE_V1 = {"sku": "CBL-001", "name": "USB-C cable 1 m", "price": 12.9, "available": True}
CABLE_V2 = {"sku": "CBL-001", "name": "USB-C cable 1 m", "price": {"cents": 1290, "currency": "BRL"}, "quantity": 120}


def operations():
    document = client.get("/openapi.json").json()
    return document, {f"{method.upper()} {path}": operation for path, methods in document["paths"].items()
                      for method, operation in methods.items()}


def test_version_1_still_answers_the_same():
    assert client.get("/v1/products/CBL-001").json() == CABLE_V1
    listed = client.get("/v1/products").json()
    assert listed[0] == CABLE_V1
    assert [product["available"] for product in listed] == [True, False]


def test_version_2_gives_exact_money_and_the_quantity():
    assert client.get("/v2/products/CBL-001").json() == CABLE_V2
    assert client.get("/v2/products/XXX-999").status_code == 404


def test_version_2_has_pages():
    page = client.get("/v2/products?limit=1").json()
    assert page == {"items": [CABLE_V2], "total": 2}
    assert [p["sku"] for p in client.get("/v2/products?limit=1&offset=1").json()["items"]] == ["LMP-001"]
    assert client.get("/v2/products?limit=101").status_code == 422


@pytest.mark.parametrize("path", ["/v1/products", "/v1/products/CBL-001"])
def test_version_1_announces_its_end(path):
    headers = client.get(path).headers
    deprecated = datetime.fromtimestamp(int(headers["deprecation"].removeprefix("@")), timezone.utc)
    assert parsedate_to_datetime(headers["sunset"]) > deprecated
    assert 'rel="successor-version"' in headers["link"]
    assert "/v2/products" in headers["link"]


def test_version_2_is_not_deprecated():
    headers = client.get("/v2/products/CBL-001").headers
    assert not {"deprecation", "sunset"} & set(headers)


def test_openapi_is_the_reviewed_contract():
    document, found = operations()

    def fields(operation):
        schema = operation["responses"]["200"]["content"]["application/json"]["schema"]
        name = schema.get("items", schema)["$ref"].rpartition("/")[2]
        return sorted(document["components"]["schemas"][name]["properties"])

    assert {name: {"operationId": operation["operationId"], "deprecated": operation.get("deprecated", False),
                   "statuses": sorted(operation["responses"]), "fields": fields(operation)}
            for name, operation in found.items()} == CONTRACT


def test_everything_public_is_explained():
    document, found = operations()
    assert document["info"]["version"].startswith("2.")
    missing = [f"{name} {part}" for name, operation in found.items()
               for part in ("summary", "description", "tags") if not operation.get(part)]
    missing += [f"{name} parameter {parameter['name']}" for name, operation in found.items()
                for parameter in operation.get("parameters", []) if not parameter.get("description")]
    for name in ("read_product", "list_products"):
        operation = next(o for o in found.values() if o["operationId"] == name)
        model = operation["responses"]["200"]["content"]["application/json"]["schema"]["$ref"].rpartition("/")[2]
        properties = document["components"]["schemas"][model]["properties"]
        missing += [f"{model}.{field}" for field, schema in properties.items() if not schema.get("description")]
    assert missing == []
