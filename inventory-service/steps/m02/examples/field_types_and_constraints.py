from datetime import date
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Field types and constraints")

Sku = Annotated[str, Field(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")]


class Product(BaseModel):
    sku: Sku
    name: str = Field(min_length=1, max_length=80)
    unit: Literal["piece", "box"] = "piece"
    price_cents: int = Field(gt=0)
    weight_kg: Decimal = Field(gt=0, max_digits=6, decimal_places=3)
    available_from: date


@app.post("/products")
def create_product(product: Product):
    return product
