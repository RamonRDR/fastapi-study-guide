import os
import secrets
from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from main import create_app, load_products
from pydantic import BaseModel, Field

app = create_app()
stock = {product.sku: product.quantity for product in load_products()}
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


class Quantity(BaseModel):
    quantity: int = Field(ge=0)


class Stock(Quantity):
    sku: str


def require_key(key: Annotated[str | None, Depends(api_key_header)]):
    # compare_digest refuses text that is not ASCII, so compare bytes.
    if key is None or not secrets.compare_digest(key.encode(), os.environ["INVENTORY_API_KEY"].encode()):
        raise HTTPException(401, "A valid key is required.", headers={"WWW-Authenticate": "APIKey"})


@app.get("/stock/{sku}")
def read_stock(sku: str) -> Stock:
    if sku not in stock:
        raise HTTPException(404, "No product has this SKU.")
    return Stock(sku=sku, quantity=stock[sku])


@app.put("/stock/{sku}", dependencies=[Depends(require_key)])
def change_stock(sku: str, data: Quantity) -> Stock:
    if sku not in stock:
        raise HTTPException(404, "No product has this SKU.")
    stock[sku] = data.quantity
    return Stock(sku=sku, quantity=data.quantity)
