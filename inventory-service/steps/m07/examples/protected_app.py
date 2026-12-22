import os
import secrets
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(title="Protected stock")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
roles = {"ana": "manager", "bruno": "viewer"}


def get_role(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        return roles[claims["sub"]]
    except (jwt.InvalidTokenError, KeyError):
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


@app.get("/stock")
def read_stock(role: Annotated[str, Depends(get_role)]):
    return {"CBL-001": 120}


@app.delete("/stock/{sku}", status_code=204)
def delete_stock(sku: str, role: Annotated[str, Depends(get_role)]):
    if role != "manager":
        raise HTTPException(403, "Not enough permissions.")
