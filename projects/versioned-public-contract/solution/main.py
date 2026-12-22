from datetime import datetime, timezone
from email.utils import format_datetime
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Path, Query, Response
from fastapi.routing import APIRoute
from pydantic import BaseModel, Field

DEPRECATED = datetime(2030, 1, 31, tzinfo=timezone.utc)
SUNSET = datetime(2030, 7, 31, tzinfo=timezone.utc)
products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290, "quantity": 120},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "price_cents": 8990, "quantity": 0},
}


def operation_id(route: APIRoute) -> str:
    return route.name


app = FastAPI(title="Inventory public contract", version="2.0.0", summary="Catalog of a fictional store.",
              openapi_tags=[{"name": "products", "description": "The public catalog."}],
              generate_unique_id_function=operation_id)


class ProductV1(BaseModel):
    sku: str
    name: str
    price: float
    available: bool


class Money(BaseModel):
    cents: int = Field(ge=0, description="The amount in the smallest unit of the currency.", examples=[1290])
    currency: Literal["BRL"] = Field(description="Code of the currency in ISO 4217.")


class ProductV2(BaseModel):
    sku: str = Field(description="Three letters, a hyphen and three digits.", examples=["CBL-001"])
    name: str = Field(description="The name shown to the customer.", examples=["USB-C cable 1 m"])
    price: Money = Field(description="The price of one unit.")
    quantity: int = Field(ge=0, description="Units in stock.", examples=[120])


class ProductPage(BaseModel):
    items: list[ProductV2] = Field(description="The products of this page, ordered by SKU.")
    total: int = Field(ge=0, description="How many products exist in all the pages.", examples=[2])


class ErrorOut(BaseModel):
    detail: str


Sku = Annotated[str, Path(description="Three letters, a hyphen and three digits.", examples=["CBL-001"])]
NOT_FOUND = {404: {"model": ErrorOut, "description": "There is no product with this SKU."}}


def find(sku: str) -> dict:
    if sku not in products:
        raise HTTPException(404, "Product not found.")
    return products[sku]


def to_v1(product: dict) -> ProductV1:
    return ProductV1(**product, price=product["price_cents"] / 100, available=product["quantity"] > 0)


def to_v2(product: dict) -> ProductV2:
    return ProductV2(**product, price=Money(cents=product["price_cents"], currency="BRL"))


def announce(response: Response):
    response.headers["Deprecation"] = f"@{int(DEPRECATED.timestamp())}"
    response.headers["Sunset"] = format_datetime(SUNSET, usegmt=True)
    response.headers["Link"] = '</v2/products>; rel="successor-version"'


v1 = APIRouter(prefix="/v1", tags=["products"], deprecated=True, dependencies=[Depends(announce)])
v2 = APIRouter(prefix="/v2", tags=["products"])


@v1.get("/products", summary="List the products (version 1)", description="Use version 2.")
def list_products_v1() -> list[ProductV1]:
    return [to_v1(product) for product in products.values()]


@v1.get("/products/{sku}", summary="Read one product (version 1)", description="Use version 2.", responses=NOT_FOUND)
def read_product_v1(sku: Sku) -> ProductV1:
    return to_v1(find(sku))


@v2.get("/products", summary="List the products", description="One page of the catalog, ordered by SKU.")
def list_products(limit: Annotated[int, Query(ge=1, le=100, description="Products in this page.")] = 20,
                  offset: Annotated[int, Query(ge=0, description="Products to skip.")] = 0) -> ProductPage:
    chosen = [to_v2(product) for _, product in sorted(products.items())][offset:offset + limit]
    return ProductPage(items=chosen, total=len(products))


@v2.get("/products/{sku}", summary="Read one product", description="The public data of a product.", responses=NOT_FOUND)
def read_product(sku: Sku) -> ProductV2:
    return to_v2(find(sku))


app.include_router(v1)
app.include_router(v2)
