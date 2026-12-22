from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Documenting operations", openapi_tags=[{"name": "products", "description": "The catalog."}])


class ProductOut(BaseModel):
    model_config = ConfigDict(json_schema_extra={"examples": [{"sku": "CBL-001", "name": "USB-C cable 1 m"}]})
    sku: str = Field(description="Three letters, a hyphen and three digits.")
    name: str


class ErrorOut(BaseModel):
    detail: str


Sku = Annotated[str, Path(description="The product code.", examples=["CBL-001"])]


@app.get("/products/{sku}", tags=["products"], summary="Read one product", response_description="The product.",
         responses={404: {"model": ErrorOut, "description": "There is no product with this SKU."}})
def read_product(sku: Sku) -> ProductOut:
    """Read the public data of a product.

    The supplier cost is **not** part of the answer.
    """
    if sku != "CBL-001":
        raise HTTPException(404, "Product not found.")
    return ProductOut(sku=sku, name="USB-C cable 1 m")


@app.get("/documented", include_in_schema=False)
def documented():
    operation = app.openapi()["paths"]["/products/{sku}"]["get"]
    return {"tags": operation["tags"], "summary": operation["summary"], "description": operation["description"],
            "responses": {status: answer["description"] for status, answer in operation["responses"].items()}}
