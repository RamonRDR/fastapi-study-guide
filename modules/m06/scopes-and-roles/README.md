# Scopes and Role-Based Authorization

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Restrict operations with OAuth2 scopes and roles and return 403 when access is denied

## Prerequisites

[The Current User Dependency](../current-user/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Being logged in is not enough. A role describes the person, such as viewer or manager. A scope describes what a token may do, such as `stock:write`. The client asks for scopes at login, and the server grants only the ones that the role allows.

`Security` works like `Depends` and adds the scopes that the route requires. `SecurityScopes` brings them to the dependency, which compares. FastAPI also shows the scopes in the documentation.

401 means that the server does not know who is calling: log in. 403 means that it knows, and the answer is no: a new login does not help.

## Examples

Ana is a manager and Bruno is a viewer. Both ask for the two scopes:

In the commands, replace the word TOKEN with the value of `access_token` from the last login.

The example is the file `inventory-service/steps/m06/examples/scopes_and_roles.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes
from users import User, authenticate, users

app = FastAPI(title="Scopes and roles")
SCOPES = {"stock:read": "Read the stock.", "stock:write": "Change the stock."}
ROLE_SCOPES = {"viewer": {"stock:read"}, "manager": {"stock:read", "stock:write"}}
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", scopes=SCOPES)
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
stock = {"CBL-001": 120}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    granted = sorted(set(form.scopes) & ROLE_SCOPES[user.role])
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    token = jwt.encode({"sub": user.username, "scope": " ".join(granted), "exp": expires}, SECRET_KEY, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer", "scope": " ".join(granted)}


def get_current_user(required: SecurityScopes, token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    challenge = f'Bearer scope="{required.scope_str}"' if required.scopes else "Bearer"
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": challenge}) from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": challenge})
    # The role is read again, so a change of role works before the token expires.
    allowed = set(claims.get("scope", "").split()) & ROLE_SCOPES[user.role]
    if not set(required.scopes) <= allowed:
        raise HTTPException(403, "Not enough permissions.")
    return user


@app.get("/stock")
def read_stock(user: Annotated[User, Security(get_current_user, scopes=["stock:read"])]):
    return stock


@app.put("/stock/{sku}")
def change_stock(sku: str, quantity: int, user: Annotated[User, Security(get_current_user, scopes=["stock:write"])]):
    if sku not in stock:
        raise HTTPException(404, "Product not found.")
    stock[sku] = quantity
    return {"sku": sku, "quantity": quantity, "changedBy": user.username}
```

Run the example in one terminal:

```bash
python -m uvicorn scopes_and_roles:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/stock -H "Authorization: Bearer TOKEN"
curl -i -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80" -H "Authorization: Bearer TOKEN"
curl -i -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80"
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl -X PUT "http://127.0.0.1:8000/stock/CBL-001?quantity=80" -H "Authorization: Bearer TOKEN"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read"}

200 application/json
{"CBL-001":120}

403 application/json
{"detail":"Not enough permissions."}

401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read stock:write"}

200 application/json
{"sku":"CBL-001","quantity":80,"changedBy":"ana"}
```

Bruno received only `stock:read`. He read the stock, and his change received 403. The same change without a token received 401. Ana received both scopes and changed the quantity.

Your token is a long text, different on each login; here the word TOKEN is in its place.

## Common errors

Granting every scope that the client asks for: always cross it with the role. Writing `if user.role == ...` in each route: declare scopes and keep the rule in one place. Scopes separated by commas: the standard uses spaces.

## Safety

Give each token only what the task needs. The example reads the role again on each request, so a person who lost the role loses the permission before the token expires. Scopes do not replace the check of the owner of each object.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Add the scopes `stock:read` and `stock:write` and the roles viewer and manager. GET /products requires reading, and PUT requires writing. Create the types `StockReader` and `StockWriter`. Confirm the three results: 200, 403 and 401.

## Summary

The role limits what may be granted, the scope limits the token, and the denial is 403.

## Navigation

[Guide](../../../README.md) · [Previous: The Current User Dependency](../current-user/README.md) · [Next: API Keys and Security Headers](../api-keys-and-security-headers/README.md)
