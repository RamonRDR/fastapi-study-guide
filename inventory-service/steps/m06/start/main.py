from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, Field

app = FastAPI(title="Inventory Service", version="0.0.7")

Sku = Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")]


class StockChange(BaseModel):
    quantity: int = Field(ge=0, le=100000)


class ProductOut(BaseModel):
    sku: str
    name: str
    quantity: int


products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "quantity": 120, "supplier_cost_cents": 610},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "quantity": 25, "supplier_cost_cents": 4100},
}


def find_product(sku: Sku) -> dict:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products():
    return list(products.values())


@app.put("/products/{sku}/stock")
def change_stock(sku: Sku, change: StockChange):
    product = find_product(sku)
    product["quantity"] = change.quantity
    return product


@app.get("/labels/{sku}")
def read_label(sku: Sku) -> ProductOut:
    return ProductOut(**find_product(sku))


# Anyone can read the supplier cost and change the stock. The M06 lessons close these doors.
