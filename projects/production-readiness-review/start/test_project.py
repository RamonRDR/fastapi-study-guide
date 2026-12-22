"""Fixed tests of the project. Change main.py, not this file. The keys are fictional."""
import asyncio
import logging
import time

import main
import pytest
from fastapi.testclient import TestClient

KEY = "fictional-key-used-only-by-these-tests"
SHOP = "https://shop.example"


@pytest.fixture
def environment(tmp_path):
    return {"INVENTORY_DATABASE_URL": f"sqlite:///{(tmp_path / 'review.db').as_posix()}",
            "INVENTORY_ADMIN_KEY": KEY, "INVENTORY_ALLOWED_ORIGINS": SHOP}


@pytest.fixture
def client(environment):
    with TestClient(main.create_app(environment), raise_server_exceptions=False) as client:
        yield client


def create(client, sku="CBL-001", name="USB-C cable 1 m", quantity=1, key=KEY):
    return client.post("/products", json={"sku": sku, "name": name, "quantity": quantity}, headers={"X-Admin-Key": key})


def test_key_comes_from_the_environment(client):
    assert create(client).status_code == 201
    assert create(client, sku="CBL-002", key="another-key").status_code == 401


@pytest.mark.parametrize("key", [None, "short"])
def test_application_does_not_start_with_a_weak_key(environment, key):
    environment.pop("INVENTORY_ADMIN_KEY")
    if key:
        environment["INVENTORY_ADMIN_KEY"] = key
    with pytest.raises(RuntimeError):
        with TestClient(main.create_app(environment)):
            pass


def test_only_known_origins_read_the_answers(client):
    assert client.get("/health", headers={"Origin": SHOP}).headers["access-control-allow-origin"] == SHOP
    assert "access-control-allow-origin" not in client.get("/health", headers={"Origin": "https://other.example"}).headers


def test_search_is_data_and_not_sql(client):
    create(client)
    assert client.get("/products", params={"search": "x' OR '1'='1"}).json() == []
    assert [p["sku"] for p in client.get("/products", params={"search": "usb"}).json()] == ["CBL-001"]


def test_list_has_a_limit(client):
    assert client.get("/products?limit=101").status_code == 422
    assert client.get("/products?limit=-1").status_code == 422


def test_invalid_and_duplicate_products_are_refused(client):
    assert create(client, sku="cable").status_code == 422
    assert create(client, quantity=-1).status_code == 422
    create(client)
    assert create(client).status_code == 409


def test_logs_do_not_have_private_data(client, caplog):
    with caplog.at_level(logging.INFO, logger="inventory"):
        create(client)
        client.get("/products?search=private-search")
    text = "\n".join(record.getMessage() for record in caplog.records if record.name == "inventory")
    assert "/products" in text
    assert KEY not in text
    assert "private-search" not in text


def test_unexpected_error_hides_the_details(client):
    def fail():
        raise RuntimeError("private-detail")

    client.app.add_api_route("/fail", fail)
    response = client.get("/fail")
    assert response.status_code == 500
    assert "private-detail" not in response.text


def test_ready_checks_the_database_and_health_does_not(client, environment, tmp_path):
    assert client.get("/ready").status_code == 200
    environment["INVENTORY_DATABASE_URL"] = f"sqlite:///{(tmp_path / 'missing' / 'review.db').as_posix()}"
    broken = TestClient(main.create_app(environment))  # Without "with", the lifespan does not run.
    assert broken.get("/health").status_code == 200
    assert broken.get("/ready").status_code == 503


def test_slow_supplier_does_not_block_the_event_loop(client, monkeypatch):
    blocked = []

    def fake_sleep(seconds):
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            return  # A thread of the pool may wait.
        blocked.append(seconds)

    monkeypatch.setattr(time, "sleep", fake_sleep)
    assert client.get("/supplier-prices").json() == {"CBL-001": 1290}
    assert blocked == []
