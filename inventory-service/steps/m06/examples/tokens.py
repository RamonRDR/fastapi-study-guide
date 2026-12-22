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
