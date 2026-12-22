from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Path, Query, status
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory Service", version="0.0.2")

products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "category": "cables", "priceCents": 1290, "quantity": 120},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "category": "lighting", "priceCents": 8990, "quantity": 15},
}

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class ProductData(BaseModel):
    name: str
    category: str
    priceCents: int
    quantity: int = 0


class NewProduct(ProductData):
    sku: str = Field(pattern=SKU_PATTERN)


def find(sku):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return products[sku]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products(category: str | None = None, limit: Annotated[int, Query(ge=1, le=50)] = 10):
    found = [p for p in products.values() if category is None or p["category"] == category]
    return found[:limit]


@app.get("/products/cheapest")
def cheapest_product():
    return min(products.values(), key=lambda p: p["priceCents"], default=None)


@app.get("/products/{sku}")
def read_product(sku: Sku, x_request_id: Annotated[str | None, Header()] = None):
    return {**find(sku), "requestId": x_request_id}


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: NewProduct):
    if product.sku in products:
        raise HTTPException(status.HTTP_409_CONFLICT, "This SKU already exists.")
    products[product.sku] = product.model_dump()
    return products[product.sku]


@app.put("/products/{sku}")
def replace_product(sku: Sku, product: ProductData):
    find(sku)
    products[sku] = {"sku": sku, **product.model_dump()}
    return products[sku]


@app.delete("/products/{sku}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(sku: Sku):
    find(sku)
    del products[sku]
