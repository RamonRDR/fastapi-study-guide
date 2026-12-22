from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Inventory public contract", version="1.0.0")
products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290, "quantity": 120},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "price_cents": 8990, "quantity": 0},
}


class ProductV1(BaseModel):
    sku: str
    name: str
    price: float
    available: bool


@app.get("/v1/products")
def list_products_v1() -> list[ProductV1]:
    return [ProductV1(**p, price=p["price_cents"] / 100, available=p["quantity"] > 0) for p in products.values()]


@app.get("/v1/products/{sku}")
def read_product_v1(sku: str) -> ProductV1:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    product = products[sku]
    return ProductV1(**product, price=product["price_cents"] / 100, available=product["quantity"] > 0)
