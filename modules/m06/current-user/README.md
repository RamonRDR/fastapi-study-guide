# The Current User Dependency

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Resolve the authenticated user through a dependency and protect routes with it

## Prerequisites

[Issuing and Validating Tokens](../tokens/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Routes should not know about tokens. A chain of dependencies does the work: `oauth2_scheme` takes the token, `get_current_user` validates it, loads the user and hands it to the route.

The type `CurrentUser` declares both things at once: this route requires login, and here is the user. When the route does not need the user, put the dependency in the router or in the decorator, with `dependencies=[Depends(get_current_user)]`.

The user is loaded on every request. In this way, a disabled account stops working immediately, even if its token has not expired.

## Examples

The module `auth.py` concentrates login and validation, and the application only declares what it needs:

In the commands, replace the word TOKEN with the value of `access_token` from the last login.

The example is the file `inventory-service/steps/m06/examples/current_user.py`:

```python
from auth import CurrentUser, get_current_user, router
from fastapi import APIRouter, Depends, FastAPI

app = FastAPI(title="Current user")
app.include_router(router)
reports = APIRouter(prefix="/reports", dependencies=[Depends(get_current_user)])


@app.get("/me")
def read_me(user: CurrentUser):
    return {"username": user.username, "role": user.role}


@app.delete("/me", status_code=204)
def disable_me(user: CurrentUser):
    user.disabled = True


@reports.get("/stock")
def stock_report():
    return {"items": 145}


app.include_router(reports)
```

`inventory-service/steps/m06/examples/auth.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from users import User, authenticate, users

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def unauthorized(detail: str) -> HTTPException:
    return HTTPException(401, detail, headers={"WWW-Authenticate": "Bearer"})


@router.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise unauthorized("Incorrect username or password.")
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    response.headers["Cache-Control"] = "no-store"
    return {"access_token": jwt.encode({"sub": user.username, "exp": expires}, SECRET_KEY, algorithm=ALGORITHM),
            "token_type": "bearer"}


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise unauthorized("Invalid or expired token.") from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise unauthorized("Invalid or expired token.")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
```

Run the example in one terminal:

```bash
python -m uvicorn current_user:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/reports/stock
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
curl http://127.0.0.1:8000/reports/stock -H "Authorization: Bearer TOKEN"
curl -i -X DELETE http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
curl -i http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
401 application/json
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"username":"bruno","role":"viewer"}

200 application/json
{"items":145}

204 application/json

401 application/json
{"detail":"Invalid or expired token."}
```

The report has no parameter for the user, but the router protects it. After the user disabled the account, the same token, still inside its validity, received 401.

Your token is a long text, different on each login; here the word TOKEN is in its place.

## Common errors

Reading the token again in each route: the rule gets different versions; use one dependency. Protecting route by route and forgetting the new one: protect the router. Trusting a name that comes in the body or in the URL: the identity comes only from the token.

## Safety

The login, the invalid token and the disabled account give the same kind of answer, 401. Never return the `User` object itself, because it carries the hash; the route `/me` chooses the fields.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Write `get_current_user` and the type `CurrentUser` in `security.py`. Protect GET /products and PUT /products/{sku}/stock, and make GET /me return the name and the role. GET /health remains public.

## Summary

One dependency turns the token into a user, and the routes only declare it.

## Navigation

[Guide](../../../README.md) · [Previous: Issuing and Validating Tokens](../tokens/README.md) · [Next: Scopes and Role-Based Authorization](../scopes-and-roles/README.md)
