from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from security import ApiClient, CurrentUser, StockReader, StockWriter, router

app = FastAPI(title="Inventory Service", version="0.0.8")
app.include_router(router)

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


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


# Added last, so it is the outermost layer and also answers the preflight requests.
app.add_middleware(CORSMiddleware, allow_origins=["http://127.0.0.1:5500"], allow_methods=["GET", "PUT"],
                   allow_headers=["Authorization", "Content-Type"])


def find_product(sku: str) -> dict:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/me")
def read_me(user: CurrentUser):
    return {"username": user.username, "role": user.role}


@app.get("/products")
def list_products(user: StockReader) -> list[ProductOut]:
    return [ProductOut(**product) for product in products.values()]


@app.put("/products/{sku}/stock")
def change_stock(sku: Sku, change: StockChange, user: StockWriter) -> ProductOut:
    product = find_product(sku)
    product["quantity"] = change.quantity
    return ProductOut(**product)


@app.get("/labels/{sku}")
def read_label(sku: Sku, client: ApiClient) -> ProductOut:
    return ProductOut(**find_product(sku))
