from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Inventory Service", version="1.0.0")
products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "price_cents": 8990},
}


class ProductOut(BaseModel):
    sku: str
    name: str
    price: float


def to_output(product: dict) -> ProductOut:
    return ProductOut(sku=product["sku"], name=product["name"], price=product["price_cents"] / 100)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products() -> list[ProductOut]:
    return [to_output(product) for product in products.values()]


@app.get("/products/{sku}")
def read_product(sku: str) -> ProductOut:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return to_output(products[sku])


# The contract works, but it says little, and the price in float must change. The M09 lessons do this.
