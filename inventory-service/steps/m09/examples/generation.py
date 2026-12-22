from typing import Annotated

from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI(title="OpenAPI generation", version="1.0.0")


class StockOut(BaseModel):
    sku: str
    quantity: int = Field(ge=0, description="Units on the shelf.")


@app.get("/stock/{sku}")
def read_stock(sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")],
               reserve: Annotated[int, Query(ge=0)] = 0) -> StockOut:
    """Units available after the reserve."""
    return StockOut(sku=sku, quantity=max(120 - reserve, 0))


@app.get("/explained", include_in_schema=False)
def explain():
    document = app.openapi()
    operation = document["paths"]["/stock/{sku}"]["get"]
    return {
        "openapi": document["openapi"],
        "paths": list(document["paths"]),
        "operationId": operation["operationId"],
        "description": operation["description"],
        "parameters": operation["parameters"],
        "responses": list(operation["responses"]),
        "response_model": operation["responses"]["200"]["content"]["application/json"]["schema"],
        "StockOut": document["components"]["schemas"]["StockOut"],
    }
