from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Pagination")


class Product(BaseModel):
    sku: str
    category: str
    price_cents: int


class ProductPage(BaseModel):
    items: list[Product]
    total: int
    limit: int
    offset: int


products = [
    Product(sku="CBL-001", category="cables", price_cents=1290),
    Product(sku="CBL-002", category="cables", price_cents=2490),
    Product(sku="CBL-003", category="cables", price_cents=1290),
    Product(sku="LMP-001", category="lighting", price_cents=8990),
]


@app.get("/products")
def list_products(
    category: str | None = None,
    sort: Literal["sku", "price_cents", "-price_cents"] = "sku",
    limit: Annotated[int, Query(ge=1, le=50)] = 2,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ProductPage:
    found = [p for p in products if category is None or p.category == category]
    found.sort(key=lambda p: p.sku)
    if sort != "sku":
        found.sort(key=lambda p: p.price_cents, reverse=sort.startswith("-"))
    return ProductPage(items=found[offset:offset + limit], total=len(found), limit=limit, offset=offset)
