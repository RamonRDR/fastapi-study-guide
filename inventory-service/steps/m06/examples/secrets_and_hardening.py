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
