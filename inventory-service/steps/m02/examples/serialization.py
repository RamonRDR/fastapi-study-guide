from datetime import date
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

app = FastAPI(title="Serialization")


class Product(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    sku: str
    weight_kg: Decimal
    available_from: date


product = Product(sku="CBL-001", weight_kg=Decimal("0.050"), available_from=date(2026, 1, 15))


@app.get("/product")
def read_product() -> Product:
    return product


@app.get("/dumps")
def show_dumps():
    return {
        "python": str(product.model_dump()),
        "json": product.model_dump(mode="json"),
        "byAlias": product.model_dump(mode="json", by_alias=True, exclude={"sku"}),
    }


@app.post("/product")
def receive_product(received: Product) -> Product:
    return received
