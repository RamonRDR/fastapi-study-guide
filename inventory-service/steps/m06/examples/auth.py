import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from users import User, authenticate, users

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
SECRET_KEY = os.environ.get("PRACTICE_SECRET_KEY") or secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def unauthorized(detail: str) -> HTTPException:
    return HTTPException(401, detail, headers={"WWW-Authenticate": "Bearer"})


@router.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response):
    user = authenticate(form.username, form.password)
    if user is None:
        raise unauthorized("Incorrect username or password.")
    expires = datetime.now(timezone.utc) + timedelta(minutes=15)
    response.headers["Cache-Control"] = "no-store"
    return {"access_token": jwt.encode({"sub": user.username, "exp": expires}, SECRET_KEY, algorithm=ALGORITHM),
            "token_type": "bearer"}


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise unauthorized("Invalid or expired token.") from None
    user = users.get(claims["sub"])
    if user is None or user.disabled:
        raise unauthorized("Invalid or expired token.")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
