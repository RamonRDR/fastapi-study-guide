from fastapi import HTTPException
from main import Product, create_app, load_products
from pydantic import BaseModel, ConfigDict, Field

app = create_app()
drafts = {product.sku: product for product in load_products()}


class ProductChanges(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # The types do not accept null. The defaults are never used: exclude_unset leaves them out.
    name: str = Field(default="", min_length=1)
    priceCents: int = Field(default=0, ge=0)


def find(sku):
    if sku not in drafts:
        raise HTTPException(404, "No product has this SKU.")
    return drafts[sku]


@app.get("/drafts/{sku}")
def read_draft(sku: str) -> Product:
    return find(sku)


@app.patch("/drafts/{sku}")
def change_draft(sku: str, changes: ProductChanges) -> Product:
    drafts[sku] = find(sku).model_copy(update=changes.model_dump(exclude_unset=True))
    return drafts[sku]
