from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Input and output models")


class ProductBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    price_cents: int = Field(gt=0)


class ProductCreate(ProductBase):
    sku: str


class ProductUpdate(ProductBase):
    pass


class ProductRead(BaseModel):
    id: int
    sku: str
    name: str
    price_cents: int


rows = {}


@app.post("/products", status_code=201)
def create_product(product: ProductCreate) -> ProductRead:
    row = {"id": len(rows) + 1, "supplier_cost_cents": 700, **product.model_dump()}
    rows[row["id"]] = row
    return ProductRead(**row)


@app.put("/products/{product_id}")
def replace_product(product_id: int, product: ProductUpdate) -> ProductRead:
    if product_id not in rows:
        raise HTTPException(404, "Product not found.")
    rows[product_id].update(product.model_dump())
    return ProductRead(**rows[product_id])
