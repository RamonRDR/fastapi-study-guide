# API Keys and Security Headers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Accept API keys safely and add security headers to responses

## Prerequisites

[Scopes and Role-Based Authorization](../scopes-and-roles/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A machine, such as a label printer, has no password to type. It uses an API key: a long random text, sent in a header. The key identifies a program, not a person, and each client has its own.

The server stores only the hash of the key. Here SHA-256 is enough, because a random key of 32 bytes cannot be guessed, different from a password. `compare_digest` compares in constant time.

Security headers instruct the client. `X-Content-Type-Options: nosniff` prevents the browser from guessing another type, and `Cache-Control: no-store` prevents copies of private answers. A middleware adds them to every answer.

## Examples

One route requires the key, and all of them receive the headers:

The example is the file `inventory-service/steps/m06/examples/api_keys_and_security_headers.py`:

```python
import hashlib
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.security import APIKeyHeader

app = FastAPI(title="API keys and security headers")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
# Only the hash of each key is stored. The fictional key itself is in the requests folder.
KEY_HASHES = {"label-printer": "0487a1aebeb3cbf2b172da68e7af134d131f98cabafca2ec3d820cd246970a67"}


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


def get_client(key: Annotated[str | None, Depends(api_key_header)]) -> str:
    received = hashlib.sha256((key or "").encode()).hexdigest()
    for name, stored in KEY_HASHES.items():
        if secrets.compare_digest(received, stored):
            return name
    raise HTTPException(401, "Missing or invalid API key.", headers={"WWW-Authenticate": "APIKey"})


@app.get("/labels/{sku}")
def read_label(sku: str, client: Annotated[str, Depends(get_client)]):
    return {"sku": sku, "client": client}


@app.get("/health")
def health():
    return {"status": "ok"}
```

The request file is `inventory-service/steps/m06/requests/api-key.txt`:

```text
X-API-Key: practice-key-label-printer
```

Run the example in one terminal:

```bash
python -m uvicorn api_keys_and_security_headers:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/labels/CBL-001
curl -i http://127.0.0.1:8000/labels/CBL-001 -H "@inventory-service/steps/m06/requests/api-key.txt"
curl -i http://127.0.0.1:8000/health
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
401 application/json
www-authenticate: APIKey
x-content-type-options: nosniff
cache-control: no-store
{"detail":"Missing or invalid API key."}

200 application/json
x-content-type-options: nosniff
cache-control: no-store
{"sku":"CBL-001","client":"label-printer"}

200 application/json
x-content-type-options: nosniff
cache-control: no-store
{"status":"ok"}
```

Without the key, 401. With it, the server recognized the client by name. The three answers have the headers, including the error.

## Common errors

Accepting the key in the URL: it stays in logs and in the history. One key for all clients: it is not possible to revoke only one. A key without random content, such as a name with a year: it can be guessed, and the fast hash no longer protects it.

## Safety

The key in the requests folder is fictional and only for this practice; that is why it is a readable text and is in the repository. Create a real one with `secrets.token_urlsafe(32)`, show it once and store it outside the code. With HTTPS, also send `Strict-Transport-Security`, normally in the proxy.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Protect GET /labels/{sku} with an API key for the label printer. Store only the hash. Add a middleware with the two headers and confirm with `curl -i` that a 404 also has them.

## Summary

One random key per client, stored as a hash, and security headers on every answer.

## Navigation

[Guide](../../../README.md) · [Previous: Scopes and Role-Based Authorization](../scopes-and-roles/README.md) · [Next: CORS Configuration](../cors/README.md)
