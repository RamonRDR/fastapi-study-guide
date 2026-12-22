import os
import secrets
from collections.abc import Iterator
from contextlib import asynccontextmanager
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Path
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

SECRET_KEY = os.environ.get("INVENTORY_SECRET_KEY") or secrets.token_urlsafe(32)
ROLES = {"ana": "manager", "bruno": "viewer"}
engine = create_engine(os.environ.get("INVENTORY_DATABASE_URL", "sqlite:///inventory-m07.db"))
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    quantity: Mapped[int] = mapped_column(default=0)


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    sku: str
    name: str
    quantity: int


class StockExit(BaseModel):
    quantity: int = Field(ge=1, le=10000)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Inventory Service", version="0.0.9", lifespan=lifespan)


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session


def get_role(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    try:
        claims = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        return ROLES[claims["sub"]]
    except (jwt.InvalidTokenError, KeyError):
        raise HTTPException(401, "Invalid or expired token.", headers={"WWW-Authenticate": "Bearer"}) from None


def get_manager(role: Annotated[str, Depends(get_role)]) -> str:
    if role != "manager":
        raise HTTPException(403, "Not enough permissions.")
    return role


def remaining(quantity: int, taken: int) -> int:
    """The quantity after an exit. The stock may reach zero, but never less."""
    if taken >= quantity:
        raise HTTPException(409, "There is not enough stock.")
    return quantity - taken


Database = Annotated[Session, Depends(get_session)]
Sku = Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products/{sku}", dependencies=[Depends(get_role)])
def read_product(sku: Sku, session: Database) -> ProductOut:
    product = session.get(Product, sku)
    if product is None:
        raise HTTPException(404, "Product not found.")
    return ProductOut.model_validate(product)


@app.post("/products/{sku}/exits", dependencies=[Depends(get_manager)])
def take_stock(sku: Sku, movement: StockExit, session: Database) -> ProductOut:
    product = session.get(Product, sku)
    if product is None:
        raise HTTPException(404, "Product not found.")
    product.quantity = remaining(product.quantity, movement.quantity)
    session.commit()
    return ProductOut.model_validate(product)


# This version has one planted error. The tests of the M07 lessons find it.
