import hashlib
import os
import secrets
import time
from datetime import datetime, timedelta, timezone
from threading import Lock
from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException, Request, Response, Security
from fastapi.security import APIKeyHeader, OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes
from users import User, authenticate, users

SCOPES = {"stock:read": "Read the stock.", "stock:write": "Change the stock."}
ROLE_SCOPES = {"viewer": {"stock:read"}, "manager": {"stock:read", "stock:write"}}
SECRET_KEY = os.environ.get("INVENTORY_SECRET_KEY") or secrets.token_urlsafe(32)
if len(SECRET_KEY) < 32:
    raise RuntimeError("INVENTORY_SECRET_KEY needs at least 32 characters.")
ALGORITHM = "HS256"
LOGIN_LIMIT, LOGIN_WINDOW = 5, 60
# Only the hash of each key is stored. The fictional key itself is in the requests folder.
KEY_HASHES = {"label-printer": "0487a1aebeb3cbf2b172da68e7af134d131f98cabafca2ec3d820cd246970a67"}

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", scopes=SCOPES)
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
lock = Lock()
login_windows: dict[str, tuple[float, int]] = {}


def limit_logins(request: Request):
    client, now = request.client.host, time.monotonic()
    with lock:
        for name in [name for name, (start, _) in login_windows.items() if now - start >= LOGIN_WINDOW]:
            del login_windows[name]
        start, count = login_windows.get(client, (now, 0))
        login_windows[client] = (start, count + 1)
    if count >= LOGIN_LIMIT:
        raise HTTPException(429, "Too many requests.", headers={"Retry-After": str(LOGIN_WINDOW)})


@router.post("/token", dependencies=[Depends(limit_logins)])
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    scope = " ".join(sorted(set(form.scopes) & ROLE_SCOPES[user.role]))
    claims = {"sub": user.username, "scope": scope, "exp": datetime.now(timezone.utc) + timedelta(minutes=15)}
    return {"access_token": jwt.encode(claims, SECRET_KEY, algorithm=ALGORITHM), "token_type": "bearer", "scope": scope}


def get_current_user(required: SecurityScopes, token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    challenge = {"WWW-Authenticate": f'Bearer scope="{required.scope_str}"' if required.scopes else "Bearer"}
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers=challenge) from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise HTTPException(401, "Invalid or expired token.", headers=challenge)
    allowed = set(claims.get("scope", "").split()) & ROLE_SCOPES[user.role]
    if not set(required.scopes) <= allowed:
        raise HTTPException(403, "Not enough permissions.")
    return user


def get_client(key: Annotated[str | None, Depends(api_key_header)]) -> str:
    received = hashlib.sha256((key or "").encode()).hexdigest()
    for name, stored in KEY_HASHES.items():
        if secrets.compare_digest(received, stored):
            return name
    raise HTTPException(401, "Missing or invalid API key.", headers={"WWW-Authenticate": "APIKey"})


CurrentUser = Annotated[User, Security(get_current_user)]
StockReader = Annotated[User, Security(get_current_user, scopes=["stock:read"])]
StockWriter = Annotated[User, Security(get_current_user, scopes=["stock:write"])]
ApiClient = Annotated[str, Depends(get_client)]
