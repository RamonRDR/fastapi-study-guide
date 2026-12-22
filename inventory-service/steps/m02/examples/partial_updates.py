from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Partial updates")


class Product(BaseModel):
    name: str
    price_cents: int = Field(gt=0)
    note: str | None = None


class ProductPatch(BaseModel):
    name: str = "unused"
    price_cents: int = Field(default=1, gt=0)
    note: str | None = None


stored = {"value": Product(name="USB-C cable 1 m", price_cents=1290, note="Blue box")}


@app.get("/product")
def read_product() -> Product:
    return stored["value"]


@app.patch("/product")
def update_product(patch: ProductPatch) -> Product:
    changes = patch.model_dump(exclude_unset=True)
    stored["value"] = stored["value"].model_copy(update=changes)
    return stored["value"]
