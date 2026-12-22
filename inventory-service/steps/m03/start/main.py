from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, status
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory Service", version="0.0.4")

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class Product(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(default=0, ge=0)


products = {"CBL-001": Product(sku="CBL-001", name="USB-C cable 1 m", quantity=120),
            "LMP-001": Product(sku="LMP-001", name="Desk lamp", quantity=15)}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products(limit: Annotated[int, Query(ge=1, le=50)] = 10,
                  offset: Annotated[int, Query(ge=0)] = 0) -> list[Product]:
    return list(products.values())[offset:offset + limit]


@app.get("/products/{sku}")
def read_product(sku: Sku) -> Product:
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return products[sku]


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: Product) -> Product:
    if product.sku in products:
        raise HTTPException(status.HTTP_409_CONFLICT, "This SKU already exists.")
    products[product.sku] = product
    return product


# Each M03 lesson asks you to move a part of this file to a better place.
