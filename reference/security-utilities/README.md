# Security Utilities

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Security Utilities category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## OAuth2PasswordBearer

Reads the token of the `Authorization: Bearer` header. It only extracts the text: you must still verify the token.

Signature:

```text
OAuth2PasswordBearer(tokenUrl, scopes=..., auto_error=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
bearer = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/token-text")
def token_text(token: Annotated[str, Depends(bearer)]):
    return token


client = TestClient(app)
assert client.get("/token-text", headers={"Authorization": "Bearer abc"}).json() == "abc"
assert client.get("/token-text").status_code == 401
```

Lesson: [The OAuth2 Password Flow](../../modules/m06/oauth2-password-flow/README.md)

## OAuth2PasswordRequestForm

Reads the login form: `username`, `password` and the list `scopes`. It does not check the password.

Signature:

```text
OAuth2PasswordRequestForm
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/form")
def read_form(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    return [form.username, form.scopes]


data = {"username": "ana", "password": "practice-only", "scope": "stock:read stock:write"}
assert TestClient(app).post("/form", data=data).json() == ["ana", ["stock:read", "stock:write"]]
```

Lesson: [The OAuth2 Password Flow](../../modules/m06/oauth2-password-flow/README.md)

## Security and SecurityScopes

Like Depends, but with the scopes that the route requires. The dependency receives them in `SecurityScopes`.

Signature:

```text
Security(dependency, scopes=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Security
from fastapi.security import SecurityScopes
from fastapi.testclient import TestClient

app = FastAPI()


def required(scopes: SecurityScopes):
    return scopes.scopes


@app.get("/stock")
def read_stock(scopes: Annotated[list, Security(required, scopes=["stock:read"])]):
    return scopes


assert TestClient(app).get("/stock").json() == ["stock:read"]
```

Lesson: [Scopes and Role-Based Authorization](../../modules/m06/scopes-and-roles/README.md)

## APIKeyHeader

Reads a key from a header and documents it. Compare the key with `secrets.compare_digest`.

Signature:

```text
APIKeyHeader(name=..., auto_error=...)
```

```python
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import APIKeyHeader
from fastapi.testclient import TestClient

app = FastAPI()
KEY = secrets.token_urlsafe(32)


@app.get("/report")
def read_report(key: Annotated[str, Depends(APIKeyHeader(name="X-API-Key"))]):
    if not secrets.compare_digest(key.encode(), KEY.encode()):
        raise HTTPException(401, "Invalid key.")
    return "ok"


client = TestClient(app)
assert client.get("/report", headers={"X-API-Key": KEY}).json() == "ok"
assert client.get("/report", headers={"X-API-Key": "other"}).status_code == 401
```

Lesson: [API Keys and Security Headers](../../modules/m06/api-keys-and-security-headers/README.md)

## HTTPBearer

Reads a bearer token that comes from another system, when your API has no login route.

Signature:

```text
HTTPBearer(auto_error=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/scheme")
def scheme(value: Annotated[HTTPAuthorizationCredentials, Depends(HTTPBearer())]):
    return [value.scheme, value.credentials]


assert TestClient(app).get("/scheme", headers={"Authorization": "Bearer abc"}).json() == ["Bearer", "abc"]
```

Only in this reference. Related lesson: [The Current User Dependency](../../modules/m06/current-user/README.md)

## HTTPBasic

Reads a username and password sent in each request. They are only encoded, not encrypted, so HTTPS is required.

Signature:

```text
HTTPBasic(realm=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/who")
def who(user: Annotated[HTTPBasicCredentials, Depends(HTTPBasic())]):
    return user.username


client = TestClient(app)
assert client.get("/who", auth=("ana", "practice-only")).json() == "ana"
assert client.get("/who").headers["www-authenticate"] == "Basic"
```

Only in this reference. Related lesson: [Security Fundamentals for APIs](../../modules/m06/security-fundamentals/README.md)

## PasswordHash

Creates and verifies Argon2 hashes with the library pwdlib. The same password gives a different hash each time.

Signature:

```text
PasswordHash.recommended()
```

```python
from pwdlib import PasswordHash

passwords = PasswordHash.recommended()
saved = passwords.hash("practice-only")
assert saved.startswith("$argon2id$")
assert passwords.verify("practice-only", saved)
assert not passwords.verify("other", saved)
```

Lesson: [Password Hashing](../../modules/m06/password-hashing/README.md)

## jwt.encode and jwt.decode

Signs and verifies a token with the library PyJWT. Always fix the accepted algorithms and require the expiration.

Signature:

```text
decode(jwt, key, algorithms=..., options=...)
```

```python
import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pytest

key = secrets.token_urlsafe(32)
now = datetime.now(timezone.utc)
token = jwt.encode({"sub": "ana", "exp": now + timedelta(minutes=5)}, key, algorithm="HS256")
assert jwt.decode(token, key, algorithms=["HS256"], options={"require": ["exp"]})["sub"] == "ana"
expired = jwt.encode({"sub": "ana", "exp": now - timedelta(minutes=5)}, key, algorithm="HS256")
with pytest.raises(jwt.ExpiredSignatureError):
    jwt.decode(expired, key, algorithms=["HS256"])
```

Lesson: [Issuing and Validating Tokens](../../modules/m06/tokens/README.md)

## secrets

Creates random keys and compares them in constant time. Do not use the module `random` for security.

Signature:

```text
token_urlsafe(nbytes)
```

```python
import secrets

key = secrets.token_urlsafe(32)
assert len(key) == 43
assert secrets.compare_digest(key, key)
```

Lesson: [Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Exceptions and Handlers](../exceptions-and-handlers/README.md) · [Next: Application and Router Options](../app-and-router-options/README.md)
