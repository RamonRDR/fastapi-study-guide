from datetime import datetime, timezone
from email.utils import format_datetime
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Path, Response
from fastapi.routing import APIRoute
from pydantic import BaseModel, ConfigDict, Field

DEPRECATED = datetime(2030, 1, 31, tzinfo=timezone.utc)
SUNSET = datetime(2030, 7, 31, tzinfo=timezone.utc)
products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "price_cents": 8990},
}


def operation_id(route: APIRoute) -> str:
    return route.name


app = FastAPI(
    title="Inventory Service",
    version="2.0.0",
    summary="Catalog of a fictional store.",
    servers=[{"url": "http://127.0.0.1:8000", "description": "Local practice"}],
    openapi_tags=[{"name": "products", "description": "The catalog."}, {"name": "health", "description": "Is it up?"}],
    generate_unique_id_function=operation_id,
)


class ProductV1(BaseModel):
    sku: str
    name: str
    price: float = Field(description="In reais. Replaced by price_cents in version 2.")


class ProductV2(BaseModel):
    model_config = ConfigDict(json_schema_extra={
        "examples": [{"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290}]})
    sku: str
    name: str
    price_cents: int = Field(ge=0, description="In cents of real, without rounding errors.")


class ErrorOut(BaseModel):
    detail: str


Sku = Annotated[str, Path(description="Three letters, a hyphen and three digits.", examples=["CBL-001"])]
NOT_FOUND = {404: {"model": ErrorOut, "description": "There is no product with this SKU."}}


def find(sku: str) -> dict:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


def announce(response: Response):
    response.headers["Deprecation"] = f"@{int(DEPRECATED.timestamp())}"
    response.headers["Sunset"] = format_datetime(SUNSET, usegmt=True)
    response.headers["Link"] = '</v2/products>; rel="successor-version"'


# The old addresses, without a prefix, are version 1.
v1 = APIRouter(tags=["products"], deprecated=True, dependencies=[Depends(announce)])
v2 = APIRouter(prefix="/v2", tags=["products"])


def to_v1(product: dict) -> ProductV1:
    return ProductV1(sku=product["sku"], name=product["name"], price=product["price_cents"] / 100)


@v1.get("/products", summary="List the products (version 1)")
def list_products_v1() -> list[ProductV1]:
    return [to_v1(product) for product in products.values()]


@v1.get("/products/{sku}", summary="Read one product (version 1)", responses=NOT_FOUND)
def read_product_v1(sku: Sku) -> ProductV1:
    return to_v1(find(sku))


@v2.get("/products", summary="List the products")
def list_products() -> list[ProductV2]:
    return [ProductV2(**product) for product in products.values()]


@v2.get("/products/{sku}", summary="Read one product", responses=NOT_FOUND)
def read_product(sku: Sku) -> ProductV2:
    return ProductV2(**find(sku))


@app.get("/health", tags=["health"], summary="Check the service")
def health():
    return {"status": "ok"}


@app.get("/contract-summary", include_in_schema=False)
def contract_summary():
    return {f"GET {path}": methods["get"]["operationId"] + (" (deprecated)" if methods["get"].get("deprecated") else "")
            for path, methods in app.openapi()["paths"].items()}


app.include_router(v1)
app.include_router(v2)
