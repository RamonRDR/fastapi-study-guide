import hashlib
from http import HTTPStatus
from typing import Annotated, Literal

from fastapi import FastAPI, Header, Path, Query, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI(title="Inventory Service", version="0.0.5")

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class Product(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(default=0, ge=0)


class ProductPage(BaseModel):
    items: list[Product]
    total: int
    limit: int
    offset: int


class ProblemResponse(JSONResponse):
    media_type = "application/problem+json"


class InventoryError(Exception):
    status_code = 400


class ProductNotFound(InventoryError):
    status_code = 404


class DuplicateSku(InventoryError):
    status_code = 409


products = {p.sku: p for p in (
    Product(sku="CBL-001", name="USB-C cable 1 m", quantity=120),
    Product(sku="LMP-001", name="Desk lamp", quantity=15),
    Product(sku="LMP-002", name="Floor lamp", quantity=4),
)}


def problem(status: int, detail: str, headers=None, **extra) -> ProblemResponse:
    # Older Python versions still use the previous name of 422.
    title = "Unprocessable Content" if status == 422 else HTTPStatus(status).phrase
    body = {"type": "about:blank", "title": title, "status": status, "detail": detail, **extra}
    return ProblemResponse(body, status_code=status, headers=headers)


@app.exception_handler(InventoryError)
async def inventory_error(request: Request, exc: InventoryError):
    return problem(exc.status_code, str(exc))


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return problem(exc.status_code, str(exc.detail), headers=exc.headers)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    errors = [{"loc": list(error["loc"]), "type": error["type"]} for error in exc.errors()]
    return problem(422, "The request has invalid data.", errors=errors)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, exc: Exception):
    return problem(500, "Unexpected error. Try again later.")


def find(sku: str) -> Product:
    if sku not in products:
        raise ProductNotFound(f"No product has the SKU {sku}.")
    return products[sku]


def etag_of(product: Product) -> str:
    return '"' + hashlib.sha256(product.model_dump_json().encode()).hexdigest()[:16] + '"'


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products(sort: Literal["sku", "-quantity"] = "sku",
                  limit: Annotated[int, Query(ge=1, le=50)] = 10,
                  offset: Annotated[int, Query(ge=0)] = 0) -> ProductPage:
    found = sorted(products.values(), key=lambda p: p.sku)
    if sort == "-quantity":
        found.sort(key=lambda p: p.quantity, reverse=True)
    return ProductPage(items=found[offset:offset + limit], total=len(found), limit=limit, offset=offset)


@app.get("/products/{sku}", response_model=Product)
def read_product(sku: Sku, response: Response, if_none_match: Annotated[str | None, Header()] = None):
    product = find(sku)
    etag = etag_of(product)
    if if_none_match == etag:
        return Response(status_code=304, headers={"ETag": etag})
    response.headers["ETag"] = etag
    return product


@app.get("/products/{sku}/label", response_class=PlainTextResponse)
def read_label(sku: Sku):
    product = find(sku)
    return f"{product.sku} | {product.name}"


@app.post("/products", status_code=201)
def create_product(product: Product, response: Response) -> Product:
    if product.sku in products:
        raise DuplicateSku(f"The SKU {product.sku} already exists.")
    products[product.sku] = product
    response.headers["Location"] = app.url_path_for("read_product", sku=product.sku)
    return product
