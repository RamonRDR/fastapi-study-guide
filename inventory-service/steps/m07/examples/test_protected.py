import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient
from protected_app import SECRET_KEY, app

client = TestClient(app)


def bearer(username, minutes=5, key=SECRET_KEY):
    claims = {"sub": username, "exp": datetime.now(timezone.utc) + timedelta(minutes=minutes)}
    return {"Authorization": "Bearer " + jwt.encode(claims, key, algorithm="HS256")}


@pytest.mark.parametrize("headers", [
    pytest.param({}, id="no token"),
    pytest.param({"Authorization": "Bearer not-a-token"}, id="invented token"),
    pytest.param(bearer("ana", minutes=-1), id="expired token"),
    pytest.param(bearer("ana", key=secrets.token_urlsafe(32)), id="signed with another key"),
    pytest.param(bearer("carla"), id="unknown user"),
])
def test_without_a_valid_identity(headers):
    response = client.get("/stock", headers=headers)
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"


@pytest.mark.parametrize(("username", "method", "path", "expected"), [
    ("bruno", "GET", "/stock", 200),
    ("bruno", "DELETE", "/stock/CBL-001", 403),
    ("ana", "GET", "/stock", 200),
    ("ana", "DELETE", "/stock/CBL-001", 204),
])
def test_permissions(username, method, path, expected):
    assert client.request(method, path, headers=bearer(username)).status_code == expected


def test_every_route_requires_a_token():
    public = [path for path, operations in app.openapi()["paths"].items()
              for operation in operations.values() if not operation.get("security")]
    assert public == []
