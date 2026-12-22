from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status
from pydantic import BaseModel

app = FastAPI(title="Inventory Service", version="0.0.3")

Sku = Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")]


class NewProduct(BaseModel):
    sku: str
    name: str
    category: str
    price_cents: int
    quantity: int = 0


products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "category": "cables", "price_cents": 1290,
                "quantity": 120, "supplier_cost_cents": 700},
}


def find(sku):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return products[sku]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products():
    return list(products.values())


@app.get("/products/{sku}")
def read_product(sku: Sku):
    return find(sku)


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: NewProduct):
    if product.sku in products:
        raise HTTPException(status.HTTP_409_CONFLICT, "This SKU already exists.")
    products[product.sku] = {**product.model_dump(), "supplier_cost_cents": 0}
    return products[product.sku]


# Each M02 lesson asks you to change something in this file.
