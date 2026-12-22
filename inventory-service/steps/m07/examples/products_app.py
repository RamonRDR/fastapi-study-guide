from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Products")
products = {"CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m"}}


class Product(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    name: str = Field(min_length=1, max_length=80)


@app.get("/products/{sku}")
def read_product(sku: str) -> Product:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return Product(**products[sku])


@app.post("/products", status_code=201)
def create_product(product: Product, response: Response) -> Product:
    if product.sku in products:
        raise HTTPException(409, "This SKU already exists.")
    products[product.sku] = product.model_dump()
    response.headers["Location"] = f"/products/{product.sku}"
    return product
