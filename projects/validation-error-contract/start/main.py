from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Validation and error contract")
products = {"CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "quantity": 120}}


class NewProduct(BaseModel):
    sku: str
    name: str
    quantity: int = 0


@app.get("/products/{sku}")
def read_product(sku: str):
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


@app.post("/products", status_code=201)
def create_product(data: NewProduct):
    if data.sku in products:
        raise HTTPException(409, "This SKU already exists.")
    products[data.sku] = data.model_dump()
    return products[data.sku]


@app.get("/reports/stock-value")
def stock_value():
    # A real failure, kept on purpose: this product has no cost. The client must not see the details.
    return sum(product["quantity"] * product["cost_cents"] for product in products.values())
