from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, Response
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Inventory CRUD API")

# The tests empty this dictionary before each case. Keep its name: SKU -> product.
products: dict[str, dict] = {}

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]
Name = Annotated[str, Field(min_length=1, max_length=80)]
Minimum = Annotated[int, Field(ge=0)]


class NewProduct(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: Name
    min_quantity: Minimum = 0


class ProductChanges(BaseModel):
    name: Name | None = None
    min_quantity: Minimum | None = None

    @field_validator("name", "min_quantity")
    @classmethod
    def refuse_null(cls, value):
        if value is None:
            raise ValueError("send a value or leave the field out")
        return value


class Movement(BaseModel):
    change: int = Field(ge=-10000, le=10000)

    @field_validator("change")
    @classmethod
    def refuse_zero(cls, value: int) -> int:
        if value == 0:
            raise ValueError("the change must not be zero")
        return value


class ProductOut(BaseModel):
    sku: str
    name: str
    quantity: int
    min_quantity: int


def find(sku: str) -> dict:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/products", status_code=201)
def create_product(data: NewProduct, response: Response) -> ProductOut:
    if data.sku in products:
        raise HTTPException(409, "This SKU already exists.")
    products[data.sku] = {**data.model_dump(), "quantity": 0}
    response.headers["Location"] = f"/products/{data.sku}"
    return ProductOut(**products[data.sku])


@app.get("/products")
def list_products(low_stock: bool = False, limit: Annotated[int, Query(ge=1, le=100)] = 20,
                  offset: Annotated[int, Query(ge=0)] = 0) -> list[ProductOut]:
    chosen = [p for _, p in sorted(products.items()) if not low_stock or p["quantity"] < p["min_quantity"]]
    return [ProductOut(**product) for product in chosen[offset:offset + limit]]


@app.get("/products/{sku}")
def read_product(sku: Sku) -> ProductOut:
    return ProductOut(**find(sku))


@app.patch("/products/{sku}")
def change_product(sku: Sku, changes: ProductChanges) -> ProductOut:
    product = find(sku)
    product.update(changes.model_dump(exclude_unset=True))
    return ProductOut(**product)


@app.post("/products/{sku}/movements")
def move_stock(sku: Sku, movement: Movement) -> ProductOut:
    product = find(sku)
    if product["quantity"] + movement.change < 0:
        raise HTTPException(409, "There is not enough stock.")
    product["quantity"] += movement.change
    return ProductOut(**product)


@app.delete("/products/{sku}", status_code=204)
def delete_product(sku: Sku) -> None:
    if find(sku)["quantity"] > 0:
        raise HTTPException(409, "Only a product without stock can be deleted.")
    del products[sku]
