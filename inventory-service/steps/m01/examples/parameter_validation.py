from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI(title="Parameter validation")


@app.get("/products/{sku}")
def read_product(
    sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")],
):
    return {"sku": sku}


@app.get("/products")
def list_products(
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    max_price: Annotated[int | None, Query(alias="max-price", ge=0, description="Price in cents.")] = None,
    tag: Annotated[list[str] | None, Query()] = None,
):
    return {"limit": limit, "maxPrice": max_price, "tags": tag or []}
