# Testing Authentication and Authorization

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test protected routes for 401, 403 and allowed access

## Prerequisites

[Testing with an Isolated Database](../database-tests/README.md), with the environment active and the terminal in the repository folder.

## Concepts

The tests of access must prove the refusals. For each protected route, check three results: 401 without a valid identity, 403 with an identity that lacks permission, and success with the right one.

The identity fails in several ways: no token, an invented text, an expired token, a token signed with another key, a user that no longer exists. `parametrize` puts all of them in one table.

Create tokens in the tests with a small function, using the key of the test process. In these tests, do not override the authentication: it is exactly what you are checking. Override it only in tests about another subject.

## Examples

The five forms of invalid identity, a table of permissions, and a test that looks at all the routes:

The example is the file `inventory-service/steps/m07/examples/test_protected.py`:

```python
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
```

`inventory-service/steps/m07/examples/protected_app.py`:

```python
import os
import secrets
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Protected stock")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
roles = {"ana": "manager", "bruno": "viewer"}


def get_role(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        return roles[claims["sub"]]
    except (jwt.InvalidTokenError, KeyError):
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


@app.get("/stock")
def read_stock(role: Annotated[str, Depends(get_role)]):
    return {"CBL-001": 120}


@app.delete("/stock/{sku}", status_code=204)
def delete_stock(sku: str, role: Annotated[str, Depends(get_role)]):
    if role != "manager":
        raise HTTPException(403, "Not enough permissions.")
```

Run the tests. No server is needed. The output is below the command; pytest also shows the time:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_protected.py
```

```text
.......... [100%]
10 passed
```

## Expected results

Ten tests passed. The last one reads the OpenAPI document and fails when somebody adds a route without protection, even before someone writes a test for it.

## Common errors

Testing only with the administrator: every refusal passes without being tested. Expecting 403 without a token: here it is 401. A list of public routes that grows without review: write the exceptions in the test, one by one.

## Safety

The test about all routes sees only the dependencies of security that appear in OpenAPI. It confirms that the route asks for a token, not that the rule is right; the table of permissions does that. Never use a production key or a real token in tests.

## Guided activity

Work in the folder `inventory-service/steps/m07/start`. The application is in `main.py` and has one planted error; do not correct it before a test finds it. Write your tests in `test_inventory.py`, which already has the first one, and run them with this command:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Write a function `bearer(username, minutes)` and test POST /products/CBL-001/exits: without a token, with an expired one, with Bruno and with Ana. Then write the test of all routes, with `/health` as the only public one.

## Summary

Prove 401, 403 and the success, and protect the routes that do not exist yet.

## Navigation

[Guide](../../../README.md) · [Previous: Testing with an Isolated Database](../database-tests/README.md) · [Next: Fixtures, Factories and Fictional Data](../fixtures-and-factories/README.md)
