import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Response, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes
from pwdlib import PasswordHash
from pydantic import BaseModel, Field
from users import User, users

SECRET_KEY = os.environ.get("INVENTORY_SECRET_KEY") or secrets.token_urlsafe(32)
if len(SECRET_KEY) < 32:
    raise RuntimeError("INVENTORY_SECRET_KEY needs at least 32 characters.")
ALGORITHM = "HS256"
LIFETIME = timedelta(minutes=15)
SCOPES = {"stock:read": "Read the stock.", "stock:write": "Change the stock."}
ROLE_SCOPES = {"viewer": {"stock:read"}, "manager": {"stock:read", "stock:write"}}

app = FastAPI(title="Authenticated inventory")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", scopes=SCOPES)
password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("nobody has this password")
stock = {"CBL-001": 120, "LMP-001": 25}


class StockChange(BaseModel):
    quantity: int = Field(ge=0, le=100000)


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = users.get(form.username)
    # The hash is always verified, so the time does not tell whether the user exists.
    valid = password_hash.verify(form.password, user.hashed_password if user else DUMMY_HASH)
    if user is None or not valid or user.disabled:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    scope = " ".join(sorted(set(form.scopes) & ROLE_SCOPES[user.role]))
    claims = {"sub": user.username, "scope": scope, "exp": datetime.now(timezone.utc) + LIFETIME}
    response.headers["Cache-Control"] = "no-store"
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
    if not set(required.scopes) <= set(claims.get("scope", "").split()) & ROLE_SCOPES[user.role]:
        raise HTTPException(403, "Not enough permissions.")
    return user


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/stock")
def read_stock(user: Annotated[User, Security(get_current_user, scopes=["stock:read"])]):
    return stock


@app.put("/stock/{sku}")
def change_stock(sku: str, change: StockChange,
                 user: Annotated[User, Security(get_current_user, scopes=["stock:write"])]):
    if sku not in stock:
        raise HTTPException(404, "Product not found.")
    stock[sku] = change.quantity
    return {"sku": sku, "quantity": change.quantity}
