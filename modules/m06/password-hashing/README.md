# Password Hashing

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Store passwords only as salted hashes and verify them in constant time

## Prerequisites

[Security Fundamentals for APIs](../security-fundamentals/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A password must never be stored. Store its hash: a value calculated from the password that does not allow the way back. At login, the library calculates again and compares.

Fast hashes, such as SHA-256, are bad for passwords, because an attacker with the table tests billions of attempts. Argon2 is slow and uses memory on purpose. It also puts a salt, a random value, in each hash, so equal passwords have different hashes.

`PasswordHash.recommended()` from pwdlib uses Argon2id. `hash` creates the text to store, which already includes the parameters and the salt, and `verify` compares in constant time.

## Examples

The example registers a user in memory and checks passwords:

The example is the file `inventory-service/steps/m06/examples/password_hashing.py`:

```python
from fastapi import FastAPI, HTTPException
from pwdlib import PasswordHash
from pydantic import BaseModel, Field, SecretStr

app = FastAPI(title="Password hashing")
password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")
hashes: dict[str, str] = {}


class Credentials(BaseModel):
    username: str = Field(pattern=r"^[a-z]{3,20}$")
    password: SecretStr = Field(min_length=12, max_length=128)


@app.post("/users", status_code=201)
def register(data: Credentials):
    if data.username in hashes:
        raise HTTPException(409, "This name is taken.")
    hashes[data.username] = password_hash.hash(data.password.get_secret_value())
    return {"username": data.username}


@app.post("/password-checks")
def check(data: Credentials):
    stored = hashes.get(data.username, DUMMY_HASH)
    valid = password_hash.verify(data.password.get_secret_value(), stored)
    return {"valid": valid and data.username in hashes}


@app.get("/hash-facts")
def hash_facts():
    first, second = password_hash.hash("same password"), password_hash.hash("same password")
    return {
        "algorithm": first.split("$")[1],
        "parameters": first.split("$")[3],
        "equalHashes": first == second,
        "bothVerify": password_hash.verify("same password", first) and password_hash.verify("same password", second),
    }
```

The request file is `inventory-service/steps/m06/requests/register.json`:

```json
{
  "username": "carla",
  "password": "practice-password-carla"
}
```

Run the example in one terminal:

```bash
python -m uvicorn password_hashing:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/register.json"
curl -X POST http://127.0.0.1:8000/password-checks -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/register.json"
curl -X POST http://127.0.0.1:8000/password-checks -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/wrong-password.json"
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/short-password.json"
curl http://127.0.0.1:8000/hash-facts
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
201 application/json
{"username":"carla"}

200 application/json
{"valid":true}

200 application/json
{"valid":false}

422 application/json
{"detail":[{"type":"too_short","loc":["body","password"],"msg":"Value should have at least 12 items after validation, not 5","input":"short","ctx":{"field_type":"Value","min_length":12,"actual_length":5}}]}

200 application/json
{"algorithm":"argon2id","parameters":"m=65536,t=3,p=4","equalHashes":false,"bothVerify":true}
```

The right password was accepted and the wrong one was not. The last answer shows the parameters inside the hash and the effect of the salt: two hashes of the same password are different, and both are verified.

## Common errors

Comparing hashes with `==` after hashing again: the salt changes, so they never match; use `verify`. Cutting the password or refusing symbols: accept long passwords, with a high limit only to avoid abuse. Answering faster when the user does not exist: the example verifies a dummy hash to spend the same time.

## Safety

Look at the 422 answer: the validation returned the refused password in `input`. It goes back only to who sent it, but it must not reach your logs, so do not record request bodies or validation errors of these routes. Use invented passwords in this practice, never one of yours.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Create `users.py` in the start folder with a class `User` (`username`, `role`, `hashed_password`, `disabled`) and two fictional users. Create their hashes once with `PasswordHash.recommended().hash` in the Python console and paste only the hashes into the file. Write `authenticate(username, password)`, which returns the user or `None`.

## Summary

Store only slow, salted hashes, and let the library verify them.

## Navigation

[Guide](../../../README.md) · [Previous: Security Fundamentals for APIs](../security-fundamentals/README.md) · [Next: The OAuth2 Password Flow](../oauth2-password-flow/README.md)
