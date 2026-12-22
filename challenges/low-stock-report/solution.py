from typing import Annotated

from fastapi import Query
from main import create_app, load_products
from pydantic import BaseModel

app = create_app()
products = load_products()


class LowStock(BaseModel):
    sku: str
    quantity: int


@app.get("/reports/low-stock")
def low_stock(maximum: Annotated[int, Query(ge=0, le=100)] = 20) -> list[LowStock]:
    found = [product for product in products if product.quantity <= maximum]
    return sorted(found, key=lambda product: (product.quantity, product.sku))
