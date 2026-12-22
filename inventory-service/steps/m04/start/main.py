from typing import Annotated

from fastapi import FastAPI, Path
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory Service", version="0.0.5")

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class Product(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(default=0, ge=0)


products = {p.sku: p for p in (
    Product(sku="CBL-001", name="USB-C cable 1 m", quantity=120),
    Product(sku="LMP-001", name="Desk lamp", quantity=15),
    Product(sku="LMP-002", name="Floor lamp", quantity=4),
)}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products() -> list[Product]:
    return list(products.values())


@app.get("/products/{sku}")
def read_product(sku: Sku) -> Product:
    return products[sku]


@app.post("/products", status_code=201)
def create_product(product: Product) -> Product:
    products[product.sku] = product
    return product


# Each M04 lesson asks you to improve the errors and responses of this file.
