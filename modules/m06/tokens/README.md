# Issuing and Validating Tokens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Issue signed, expiring tokens and reject invalid or expired tokens with 401

## Prerequisites

[The OAuth2 Password Flow](../oauth2-password-flow/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A JWT carries its own data. It has three parts separated by dots: header, claims and signature. The server signs with a secret key, and later it only checks the signature, without looking for the token in a table.

The claims used here are registered names: `sub` is the user, `iat` the moment of creation and `exp` the moment when it expires. PyJWT refuses an expired token by itself.

When reading, say which algorithms are accepted and which claims are required. Every failure becomes the same 401. Use short lifetimes, such as 15 minutes, because a signed token remains valid until it expires.

## Examples

The example issues a valid token and one that is already expired:

In the commands, replace the word TOKEN with the value of `access_token` from the last login.

The example is the file `inventory-service/steps/m06/examples/tokens.py`:

```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Tokens")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="demo-tokens")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def create_token(username: str, lifetime: timedelta) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": username, "iat": now, "exp": now + lifetime}, SECRET_KEY, algorithm=ALGORITHM)


def read_token(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


# Only for this example: it gives a token to anybody, even one that has already expired.
@app.post("/demo-tokens")
def issue_demo_token(seconds: Annotated[int, Query(ge=-60, le=900)] = 900):
    return {"access_token": create_token("ana", timedelta(seconds=seconds)), "token_type": "bearer"}


@app.get("/claims")
def read_claims(claims: Annotated[dict, Depends(read_token)]):
    return {"sub": claims["sub"], "lifetimeSeconds": claims["exp"] - claims["iat"]}
```

Run the example in one terminal:

```bash
python -m uvicorn tokens:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -X POST http://127.0.0.1:8000/demo-tokens
curl http://127.0.0.1:8000/claims -H "Authorization: Bearer TOKEN"
curl -i http://127.0.0.1:8000/claims -H "Authorization: Bearer not-a-token"
curl -X POST "http://127.0.0.1:8000/demo-tokens?seconds=-60"
curl -i http://127.0.0.1:8000/claims -H "Authorization: Bearer TOKEN"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"sub":"ana","lifetimeSeconds":900}

401 application/json
www-authenticate: Bearer
{"detail":"Invalid or expired token."}

200 application/json
{"access_token":"TOKEN","token_type":"bearer"}

401 application/json
www-authenticate: Bearer
{"detail":"Invalid or expired token."}
```

The first token was accepted and lasts 900 seconds. The invented text and the expired token received the same 401, without details about the reason.

Your token is a long text, different on each login; here the word TOKEN is in its place.

## Common errors

Putting a password or personal data in the claims: the token is signed, not encrypted, and anyone reads it. Reading with `verify_signature` off: any token passes. Not fixing `algorithms`: the token would choose how it is verified. All tokens failing after a restart: without the variable, the key is new each time.

## Safety

The key never goes into the code. The example reads `PRACTICE_SECRET_KEY` and, without it, creates a random key that lasts while the server runs. This command creates one; HS256 needs at least 32 bytes:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Replace the dictionary of tokens with JWT: create `security.py` with a function that issues the token for 15 minutes and another that reads it. Take the key from `INVENTORY_SECRET_KEY` and refuse to start with a short key. Change one letter in the middle of your token and confirm the 401.

## Summary

Sign, set an expiry, fix the algorithm, and answer every failure in the same way.

## Navigation

[Guide](../../../README.md) · [Previous: The OAuth2 Password Flow](../oauth2-password-flow/README.md) · [Next: The Current User Dependency](../current-user/README.md)
