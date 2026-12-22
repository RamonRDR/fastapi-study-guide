"""Fixed tests of the project. Change main.py, not this file."""
import json
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing

import pytest
from fastapi.testclient import TestClient
from main import create_app

CABLE = {"sku": "CBL-001", "name": "USB-C cable 1 m", "tags": ["cable", "usb"]}


@pytest.fixture
def path(tmp_path):
    return tmp_path / "catalog.db"


@pytest.fixture
def start(path):
    def make():
        return TestClient(create_app(f"sqlite:///{path.as_posix()}"))

    return make


def test_contract_did_not_change(start):
    with start() as client:
        created = client.post("/products", json=CABLE)
        assert (created.status_code, created.json()) == (201, {**CABLE, "quantity": 0})
        assert client.get("/products").json() == [created.json()]
        assert client.get("/products/CBL-001").json() == created.json()
        assert client.get("/products/XXX-999").json() == {"detail": "Product not found."}
        assert client.post("/products", json=CABLE).json() == {"detail": "This SKU already exists."}
        assert client.post("/products/CBL-001/movements", json={"change": -1}).status_code == 409


def test_products_survive_a_restart(start):
    with start() as client:
        client.post("/products", json=CABLE)
        client.post("/products/CBL-001/movements", json={"change": 7})
    with start() as client:
        assert client.get("/products").json() == [{**CABLE, "quantity": 7}]


def test_list_order_does_not_depend_on_the_creation(start):
    with start() as client:
        for sku in ("MSE-001", "CBL-001", "LMP-001"):
            client.post("/products", json={**CABLE, "sku": sku})
        assert [product["sku"] for product in client.get("/products").json()] == ["CBL-001", "LMP-001", "MSE-001"]


def test_text_is_data_and_not_sql(start):
    name = "x'); DROP TABLE product; --"
    with start() as client:
        client.post("/products", json={**CABLE, "name": name})
        assert client.get("/products/CBL-001").json()["name"] == name


def test_no_movement_is_lost(start):
    with start() as client:
        client.post("/products", json=CABLE)
        with ThreadPoolExecutor(8) as pool:
            answers = list(pool.map(lambda _: client.post("/products/CBL-001/movements", json={"change": 1}), range(40)))
        assert {answer.status_code for answer in answers} == {200}
        assert client.get("/products/CBL-001").json()["quantity"] == 40


def test_the_database_protects_the_quantity(start, path):
    with start() as client:
        client.post("/products", json=CABLE)
    with closing(sqlite3.connect(path)) as database, pytest.raises(sqlite3.IntegrityError):
        database.execute("UPDATE product SET quantity = -1")


def test_models_of_the_database_do_not_appear_in_the_contract():
    schemas = create_app("sqlite://").openapi()["components"]["schemas"]
    assert {"NewProduct", "ProductOut", "Movement"} <= set(schemas)
    assert "tag_id" not in json.dumps(schemas)
