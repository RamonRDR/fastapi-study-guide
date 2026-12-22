"""Fixed tests of the project. Change main.py, not this file. The people and passwords are fictional."""
import base64
import json
import time

import main
import pytest
from fastapi.testclient import TestClient
from users import users

client = TestClient(main.app)
BOTH = "stock:read stock:write"


def login(username, scope=BOTH, password=None):
    form = {"grant_type": "password", "username": username, "scope": scope,
            "password": password or f"practice-password-{username}"}
    return client.post("/token", data=form)


def bearer(username, scope=BOTH):
    return {"Authorization": "Bearer " + login(username, scope).json()["access_token"]}


def claims_of(token):
    part = token.split(".")[1]
    return json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))


def test_login_gives_a_short_token_without_private_data():
    response = login("ana")
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.headers["cache-control"] == "no-store"
    claims = claims_of(response.json()["access_token"])
    assert claims["sub"] == "ana"
    assert 0 < claims["exp"] - time.time() <= 3600
    assert "password" not in json.dumps(claims)


def test_wrong_password_and_unknown_user_give_the_same_answer():
    wrong, unknown = login("ana", password="not-the-password"), login("carla")
    assert (wrong.status_code, unknown.status_code) == (401, 401)
    assert wrong.json() == unknown.json()


@pytest.mark.parametrize("headers", [{}, {"Authorization": "Bearer not-a-token"}, {"Authorization": "Basic YTpi"}])
def test_routes_require_a_valid_token(headers):
    for method, path in (("GET", "/stock"), ("PUT", "/stock/CBL-001")):
        response = client.request(method, path, headers=headers, json={"quantity": 1} if method == "PUT" else None)
        assert response.status_code == 401
        assert response.headers["www-authenticate"].startswith("Bearer")


def test_changed_and_unsigned_tokens_are_refused():
    header, payload, signature = login("bruno").json()["access_token"].split(".")
    changed = {**claims_of(f"{header}.{payload}.{signature}"), "sub": "ana", "scope": BOTH}
    forged = base64.urlsafe_b64encode(json.dumps(changed).encode()).decode().rstrip("=")
    none = base64.urlsafe_b64encode(b'{"alg":"none","typ":"JWT"}').decode().rstrip("=")
    for token in (f"{header}.{forged}.{signature}", f"{none}.{forged}."):
        assert client.get("/stock", headers={"Authorization": "Bearer " + token}).status_code == 401


def test_viewer_reads_but_does_not_change():
    assert login("bruno").json()["scope"] == "stock:read"
    assert client.get("/stock", headers=bearer("bruno")).status_code == 200
    assert client.put("/stock/CBL-001", json={"quantity": 1}, headers=bearer("bruno")).status_code == 403


def test_manager_changes_only_with_the_scope():
    assert client.put("/stock/CBL-001", json={"quantity": 80}, headers=bearer("ana", "stock:read")).status_code == 403
    response = client.put("/stock/CBL-001", json={"quantity": 80}, headers=bearer("ana"))
    assert (response.status_code, response.json()) == (200, {"sku": "CBL-001", "quantity": 80})


def test_disabled_user_loses_access_immediately():
    headers = bearer("bruno")
    users["bruno"].disabled = True
    try:
        assert client.get("/stock", headers=headers).status_code == 401
        assert login("bruno").status_code == 401
    finally:
        users["bruno"].disabled = False


def test_only_health_and_login_are_public():
    public = {path for path, methods in main.app.openapi()["paths"].items()
              for operation in methods.values() if not operation.get("security")}
    assert public == {"/health", "/token"}
