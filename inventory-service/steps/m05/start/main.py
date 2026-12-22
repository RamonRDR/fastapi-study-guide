from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory Service", version="0.0.6")

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class NewProduct(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)


class ProductOut(NewProduct):
    quantity: int


products: dict[str, ProductOut] = {}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products() -> list[ProductOut]:
    return list(products.values())


@app.get("/products/{sku}")
def read_product(sku: Sku) -> ProductOut:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


@app.post("/products", status_code=201)
def create_product(data: NewProduct) -> ProductOut:
    if data.sku in products:
        raise HTTPException(409, "This SKU already exists.")
    products[data.sku] = ProductOut(**data.model_dump(), quantity=0)
    return products[data.sku]


# The products disappear when the server stops. The M05 lessons move them to a database.
