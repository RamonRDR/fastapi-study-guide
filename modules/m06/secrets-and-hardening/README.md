# Secrets, Rate Limits and Hardening

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Keep secrets out of code, limit abusive requests and review a hardening checklist

## Prerequisites

[CORS Configuration](../cors/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Hardening means removing what is not needed and limiting the rest. Secrets come from environment variables or from a secret manager, never from the code or from Git. `SecretStr` avoids an accidental print, because it shows only asterisks.

A rate limit slows down who tries passwords. The example counts requests per client in a window of 60 seconds and answers 429 with `Retry-After`, which says how long to wait.

A checklist before publishing:

- HTTPS in front of the application, and a user without administrator rights running it.
- Every route with its rule, and tests for 401 and 403.
- Secrets outside the code, with a plan to change them.
- Limits for login attempts, body size and page size.
- Errors without internal details, and logs without passwords or tokens.
- Dependencies with fixed versions, updated when a correction comes out.
- The documentation at `/docs` closed when the API is not public.

## Examples

The example hides the key, removes the documentation and limits the attempts:

The example is the file `inventory-service/steps/m06/examples/secrets_and_hardening.py`:

```python
import os
import secrets
import time
from threading import Lock
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import SecretStr

# None removes /docs, /redoc and /openapi.json.
app = FastAPI(title="Secrets and hardening", openapi_url=None)
SECRET_KEY = SecretStr(os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32))
LIMIT, WINDOW = 3, 60
lock = Lock()
windows: dict[str, tuple[float, int]] = {}


def limit_requests(request: Request):
    client, now = request.client.host, time.monotonic()
    with lock:
        for name in [name for name, (start, _) in windows.items() if now - start >= WINDOW]:
            del windows[name]
        start, count = windows.get(client, (now, 0))
        windows[client] = (start, count + 1)
    if count >= LIMIT:
        raise HTTPException(429, "Too many requests.", headers={"Retry-After": str(WINDOW)})


@app.get("/configuration")
def configuration():
    return {"secretKey": str(SECRET_KEY), "longEnough": len(SECRET_KEY.get_secret_value()) >= 32}


@app.post("/login-attempts", dependencies=[Depends(limit_requests)])
def attempt():
    return {"accepted": True}
```

Run the example in one terminal:

```bash
python -m uvicorn secrets_and_hardening:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/configuration
curl -i http://127.0.0.1:8000/docs
curl -X POST http://127.0.0.1:8000/login-attempts
curl -X POST http://127.0.0.1:8000/login-attempts
curl -X POST http://127.0.0.1:8000/login-attempts
curl -i -X POST http://127.0.0.1:8000/login-attempts
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"secretKey":"**********","longEnough":true}

404 application/json
{"detail":"Not Found"}

200 application/json
{"accepted":true}

200 application/json
{"accepted":true}

200 application/json
{"accepted":true}

429 application/json
retry-after: 60
{"detail":"Too many requests."}
```

The key exists and was not shown. `/docs` answers 404. The first three attempts passed and the fourth received 429. After 60 seconds the count starts again.

## Common errors

Deleting a secret in a new commit: it remains in the history, so change the secret. A limit in memory with several workers: each process counts alone; use a shared store such as Redis, or the limit of the proxy. Every client with the same address: behind a proxy, configure which one is trusted to inform the origin, and never trust `X-Forwarded-For` from anybody.

## Safety

A limit per address slows down one attacker, not a distributed attack, and may block people who share a network. Combine it with long passwords, monitoring and a second factor. Never test limits or attacks on a system that is not yours.

## Guided activity

Work in the file `inventory-service/steps/m06/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Limit POST /token to 5 attempts per minute. Then compare your list from the first activity with the routes: each one must have its rule.

In the commands, replace the word TOKEN with the value of `access_token` from the last login.

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl -i http://127.0.0.1:8000/products
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-bruno.txt"
curl http://127.0.0.1:8000/products -H "Authorization: Bearer TOKEN"
curl -i -X PUT http://127.0.0.1:8000/products/CBL-001/stock -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/stock.json"
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "@inventory-service/steps/m06/requests/login-ana.txt"
curl -X PUT http://127.0.0.1:8000/products/CBL-001/stock -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d "@inventory-service/steps/m06/requests/stock.json"
curl http://127.0.0.1:8000/labels/LMP-001 -H "@inventory-service/steps/m06/requests/api-key.txt"
curl -i http://127.0.0.1:8000/health -H "Origin: http://127.0.0.1:5500"
```

The responses, in order:

```text
401 application/json
www-authenticate: Bearer
{"detail":"Not authenticated"}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read"}

200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":120},{"sku":"LMP-001","name":"Desk lamp","quantity":25}]

403 application/json
{"detail":"Not enough permissions."}

200 application/json
{"access_token":"TOKEN","token_type":"bearer","scope":"stock:read stock:write"}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":80}

200 application/json
{"sku":"LMP-001","name":"Desk lamp","quantity":25}

200 application/json
access-control-allow-origin: http://127.0.0.1:5500
x-content-type-options: nosniff
{"status":"ok"}
```

## Summary

Secrets outside the code, limits on every entrance, and a checklist before publishing.

## Navigation

[Guide](../../../README.md) · [Previous: CORS Configuration](../cors/README.md)
