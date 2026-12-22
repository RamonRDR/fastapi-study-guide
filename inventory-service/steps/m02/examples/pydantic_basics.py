from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Pydantic basics")


class Product(BaseModel):
    sku: str
    name: str
    price_cents: int
    active: bool = True


@app.get("/from-python")
def from_python():
    product = Product(sku="CBL-001", name="USB-C cable 1 m", price_cents=1290)
    return {"type": type(product).__name__, "price": product.price_cents, "data": product.model_dump()}


@app.get("/from-json")
def from_json():
    text = '{"sku": "LMP-001", "name": "Desk lamp", "price_cents": "8990", "active": false}'
    return Product.model_validate_json(text)


@app.post("/products")
def create_product(product: Product):
    return product
