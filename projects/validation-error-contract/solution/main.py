import logging
from http import HTTPStatus
from typing import Annotated

from fastapi import FastAPI, Path, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger("uvicorn.error")


class ErrorItem(BaseModel):
    field: str
    code: str


class Problem(BaseModel):
    type: str = "about:blank"
    title: str
    status: int
    detail: str
    code: str
    errors: list[ErrorItem] = []


class ProblemResponse(JSONResponse):
    media_type = "application/problem+json"


def documented(*statuses: int) -> dict:
    return {status: {"model": Problem, "description": HTTPStatus(status).phrase} for status in statuses}


app = FastAPI(title="Validation and error contract", responses=documented(422, 500))
products = {"CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "quantity": 120}}
SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"


class NewProduct(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(default=0, ge=0, le=100000)


class InventoryError(Exception):
    status, code, detail = 400, "invalid_request", "The request is not valid."


class ProductNotFound(InventoryError):
    status, code, detail = 404, "product_not_found", "There is no product with this SKU."


class DuplicateSku(InventoryError):
    status, code, detail = 409, "duplicate_sku", "This SKU already exists."


default_openapi = app.openapi


def openapi_with_problems() -> dict:
    # FastAPI documents every model as application/json, but the errors use another media type.
    document = default_openapi()
    for operation in (operation for methods in document["paths"].values() for operation in methods.values()):
        for status, response in operation["responses"].items():
            if int(status) >= 400 and "application/json" in response["content"]:
                response["content"]["application/problem+json"] = response["content"].pop("application/json")
    return document


app.openapi = openapi_with_problems


def problem(status: int, code: str, detail: str, errors=(), headers=None) -> ProblemResponse:
    title = "Unprocessable Content" if status == 422 else HTTPStatus(status).phrase
    body = Problem(title=title, status=status, detail=detail, code=code, errors=list(errors))
    return ProblemResponse(body.model_dump(), status_code=status, headers=headers)


@app.exception_handler(InventoryError)
async def inventory_error(request: Request, error: InventoryError):
    return problem(error.status, error.code, error.detail)


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, error: StarletteHTTPException):
    code = HTTPStatus(error.status_code).phrase.lower().replace(" ", "_")
    return problem(error.status_code, code, str(error.detail), headers=error.headers)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, error: RequestValidationError):
    # The refused values stay out of the answer, because they may be private.
    errors = [ErrorItem(field=".".join(map(str, item["loc"])), code=item["type"]) for item in error.errors()]
    return problem(422, "invalid_data", "The request has invalid data.", errors)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, error: Exception):
    logger.error("unexpected error in %s %s", request.method, request.url.path)
    return problem(500, "unexpected_error", "Unexpected error. Try again later.")


@app.get("/products/{sku}", responses=documented(404))
def read_product(sku: Annotated[str, Path(pattern=SKU_PATTERN)]):
    if sku not in products:
        raise ProductNotFound
    return products[sku]


@app.post("/products", status_code=201, responses=documented(409))
def create_product(data: NewProduct):
    if data.sku in products:
        raise DuplicateSku
    products[data.sku] = data.model_dump()
    return products[data.sku]


@app.get("/reports/stock-value")
def stock_value():
    # A real failure, kept on purpose: this product has no cost. The client must not see the details.
    return sum(product["quantity"] * product["cost_cents"] for product in products.values())
