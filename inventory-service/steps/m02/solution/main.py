from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
from pydantic.alias_generators import to_camel

app = FastAPI(title="Inventory Service", version="0.0.3")

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class ApiModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True, extra="forbid")


def clean_name(value: str) -> str:
    value = " ".join(value.split())
    if not value:
        raise ValueError("the name must not be blank")
    return value


class Dimensions(ApiModel):
    width_mm: int = Field(gt=0)
    height_mm: int = Field(gt=0)


class ProductCreate(ApiModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    category: str = Field(min_length=1)
    price_cents: int = Field(gt=0)
    quantity: int = Field(default=0, ge=0)
    dimensions: Dimensions | None = None

    @field_validator("name")
    @classmethod
    def check_name(cls, value: str) -> str:
        return clean_name(value)


class ProductPatch(ApiModel):
    name: str = Field(default="unused", min_length=1, max_length=80)
    price_cents: int = Field(default=1, gt=0)
    quantity: int = Field(default=0, ge=0)

    # The same rule as in ProductCreate: a PATCH must not store what a POST refuses.
    @field_validator("name")
    @classmethod
    def check_name(cls, value: str) -> str:
        return clean_name(value)

    @model_validator(mode="after")
    def require_a_change(self):
        if not self.model_fields_set:
            raise ValueError("send at least one field")
        return self


class ProductRead(ApiModel):
    # Rows may have internal fields, such as supplier_cost_cents: leave them out.
    model_config = ConfigDict(extra="ignore")

    sku: str
    name: str
    category: str
    price_cents: int
    quantity: int
    dimensions: Dimensions | None = None


products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "category": "cables", "price_cents": 1290,
                "quantity": 120, "supplier_cost_cents": 700},
}


def find(sku):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return products[sku]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products", response_model=list[ProductRead])
def list_products():
    return list(products.values())


@app.get("/products/{sku}", response_model=ProductRead)
def read_product(sku: Sku):
    return find(sku)


@app.post("/products", status_code=status.HTTP_201_CREATED, response_model=ProductRead)
def create_product(product: ProductCreate):
    if product.sku in products:
        raise HTTPException(status.HTTP_409_CONFLICT, "This SKU already exists.")
    products[product.sku] = {**product.model_dump(), "supplier_cost_cents": 0}
    return products[product.sku]


@app.patch("/products/{sku}", response_model=ProductRead)
def update_product(sku: Sku, patch: ProductPatch):
    row = find(sku)
    row.update(patch.model_dump(exclude_unset=True))
    return row
