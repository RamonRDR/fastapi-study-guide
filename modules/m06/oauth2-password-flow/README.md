# The OAuth2 Password Flow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Implement the OAuth2 password flow with OAuth2PasswordBearer and a token endpoint

## Prerequisites

[Password Hashing](../password-hashing/README.md), with the environment active and the terminal in the repository folder.

## Concepts

In the password flow, the client sends the name and the password once, to a token endpoint, and receives an access token. The next requests carry only the token, in the header `Authorization: Bearer`.

`OAuth2PasswordRequestForm` reads the login. The standard requires a form, not JSON, with the fields `username` and `password`; the package python-multipart reads it. The answer needs `access_token` and `token_type`.

`OAuth2PasswordBearer` takes the token from the header and answers 401 when it is missing. `tokenUrl` only tells the documentation where to log in, and makes the Authorize button appear in `/docs`.

## Examples

The token of this example is a random text that the server remembers:

In the commands, replace the word TOKEN with the value of `access_token` from the last login.

The example is the file `inventory-service/steps/m06/examples/oauth2_password_flow.py`:

```python
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from users import authenticate

app = FastAPI(title="OAuth2 password flow")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
sessions: dict[str, str] = {}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    token = secrets.token_urlsafe(32)
    sessions[token] = user.username
    response.headers["Cache-Control"] = "no-store"
    return {"access_token": token, "token_type": "bearer"}


@app.get("/me")
def read_me(token: Annotated[str, Depends(oauth2_scheme)]):
    if token not in sessions:
        raise HTTPException(401, "Invalid token.", headers={"WWW-Authenticate": "Bearer"})
    return {"username": sessions[token]}
```

`inventory-service/steps/m06/examples/users.py`:

```python
from dataclasses import dataclass

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")


@dataclass
class User:
    username: str
    role: str
    hashed_password: str
    disabled: bool = False


# Fictional people. Their passwords are in the requests folder, only for this practice.
users = {
    "ana": User("ana", "manager",
                "$argon2id$v=19$m=65536,t=3,p=4$1gc54yRSmWW6fkQc5cY5IQ$lHrloqu71hODRNMXz3+jK5mHPR8BWjHO8m9H/0U9S3w"),
    "bruno": User("bruno", "viewer",
                  "$argon2id$v=19$m=65536,t=3,p=4$ZgLfyD2z8+Zb8ZxeWEaozg$an4+mZCl8UxU+I0WM8tNY4nCJADIVSkyBwiVvP5h8uo"),
}


def authenticate(username: str, password: str) -> User | None:
    user = users.get(username)
    valid = password_hash.verify(password, user.hashed_password if user else DUMMY_HASH)
    return user if user and valid and not user.disabled else None
```

The request file is `inventory-service/steps/m06/requests/login-ana.txt`:

```text
grant_type=password&username=ana&password=practice-password-ana&scope=stock:read%20stock:write
```

Run the example in one terminal:

```bash
python -m uvicorn oauth2_password_flow:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/me
curl -i -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-wrong.txt"
curl -i -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl http://127.0.0.1:8000/me -H "Authorization: Bearer TOKEN"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

401 application/json
www-authenticate: Bearer
{"detail":"Incorrect username or password."}

200 application/json
cache-control: no-store
{"access_token":"TOKEN","token_type":"bearer"}

200 application/json
{"username":"ana"}
```

The missing token and the wrong password both received 401 with `WWW-Authenticate: Bearer`. The login returned the token, and with it the server knew who was calling.

Your token is a long text, different on each login; here the word TOKEN is in its place.

## Common errors

Sending JSON to the token endpoint: the answer is 422, because the form is missing. Installing FastAPI without python-multipart: the application does not start. Saying which part was wrong, the name or the password: this confirms which users exist.

## Safety

The answer of the login has `Cache-Control: no-store`, so that no cache keeps the token. This flow is simple and good for learning, but the current OAuth security guide, RFC 9700, says not to use it, because the client sees the password. In a new product, prefer the authorization code flow with PKCE and an identity provider.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Add POST /token with `OAuth2PasswordRequestForm` and your function `authenticate`, and GET /me, which returns the name. Keep the tokens in a dictionary for now. Test the login in `/docs` with the Authorize button.

## Summary

The password travels once; after that, the token identifies the client.

## Navigation

[Guide](../../../README.md) · [Previous: Password Hashing](../password-hashing/README.md) · [Next: Issuing and Validating Tokens](../tokens/README.md)
