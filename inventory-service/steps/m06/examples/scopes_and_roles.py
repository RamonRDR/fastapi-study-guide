import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes
from users import User, authenticate, users

app = FastAPI(title="Scopes and roles")
SCOPES = {"stock:read": "Read the stock.", "stock:write": "Change the stock."}
ROLE_SCOPES = {"viewer": {"stock:read"}, "manager": {"stock:read", "stock:write"}}
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", scopes=SCOPES)
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
stock = {"CBL-001": 120}


@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = authenticate(form.username, form.password)
    if user is None:
        raise HTTPException(401, "Incorrect username or password.", headers={"WWW-Authenticate": "Bearer"})
    granted = sorted(set(form.scopes) & ROLE_SCOPES[user.role])
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    token = jwt.encode({"sub": user.username, "scope": " ".join(granted), "exp": expires}, SECRET_KEY, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer", "scope": " ".join(granted)}


def get_current_user(required: SecurityScopes, token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    challenge = f'Bearer scope="{required.scope_str}"' if required.scopes else "Bearer"
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": challenge}) from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": challenge})
    # The role is read again, so a change of role works before the token expires.
    allowed = set(claims.get("scope", "").split()) & ROLE_SCOPES[user.role]
    if not set(required.scopes) <= allowed:
        raise HTTPException(403, "Not enough permissions.")
    return user


@app.get("/stock")
def read_stock(user: Annotated[User, Security(get_current_user, scopes=["stock:read"])]):
    return stock


@app.put("/stock/{sku}")
def change_stock(sku: str, quantity: int, user: Annotated[User, Security(get_current_user, scopes=["stock:write"])]):
    if sku not in stock:
        raise HTTPException(404, "Product not found.")
    stock[sku] = quantity
    return {"sku": sku, "quantity": quantity, "changedBy": user.username}
