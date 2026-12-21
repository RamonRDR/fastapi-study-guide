"""Inventory Service 0.1.0: read-only skeleton (ADR-0005, ADR-0008).

A fictional inventory API built with the pinned FastAPI stack. It serves a
fixed dataset, binds only to 127.0.0.1 and never calls external services.
Later modules add writes, persistence, security and tests on top of it.

Run it locally (after installing requirements/runtime.txt):

    python inventory-service/app/main.py --port 8000
"""
import argparse
import json
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, Path as PathParam, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

SERVICE_VERSION = "0.1.0"
HOST = "127.0.0.1"
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "inventory.json"
SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"
PROBLEM_MEDIA_TYPE = "application/problem+json"


class Product(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    id: int = Field(ge=1)
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    priceCents: int = Field(ge=0)
    quantity: int = Field(ge=0)


class ProductList(BaseModel):
    items: list[Product]
    total: int


class Health(BaseModel):
    status: str
    serviceVersion: str


class ProblemResponse(JSONResponse):
    media_type = PROBLEM_MEDIA_TYPE


def problem(status, title, detail, headers=None, **extra):
    body = {"type": "about:blank", "title": title, "status": status, "detail": detail}
    body.update(extra)
    return ProblemResponse(body, status_code=status, headers=headers)


def load_products(path=DATA_FILE):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    products = [Product.model_validate(item) for item in data["products"]]
    skus = [product.sku for product in products]
    if len(set(skus)) != len(skus):
        raise ValueError("duplicate SKU in dataset")
    return products


def create_app(data_path=DATA_FILE):
    products = load_products(data_path)
    by_sku = {product.sku: product for product in products}
    app = FastAPI(title="Inventory Service", version=SERVICE_VERSION,
                  description="Fictional inventory API for the FastAPI Study Guide.")

    @app.exception_handler(StarletteHTTPException)
    async def http_error(request: Request, exc: StarletteHTTPException):
        if exc.status_code == 404:
            detail = exc.detail if exc.detail != "Not Found" else "No resource matches this path."
            return problem(404, "Not Found", detail)
        if exc.status_code == 405:
            # Starlette keeps allowed methods in a set; sort for a stable header.
            allowed = ", ".join(sorted(m.strip() for m in (exc.headers or {}).get("Allow", "").split(",") if m.strip()))
            return problem(405, "Method Not Allowed",
                           "This resource does not support " + request.method + ".",
                           headers={"Allow": allowed})
        return problem(exc.status_code, "Error", str(exc.detail), headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        # Only stable fields: Pydantic messages may change between versions.
        errors = [{"loc": list(error["loc"]), "type": error["type"]} for error in exc.errors()]
        return problem(422, "Unprocessable Content", "The request has invalid parameters.", errors=errors)

    @app.get("/health", response_model=Health, tags=["service"])
    def health():
        return Health(status="ok", serviceVersion=SERVICE_VERSION)

    @app.get("/products", response_model=ProductList, tags=["products"])
    def list_products():
        return ProductList(items=products, total=len(products))

    @app.get("/products/{sku}", response_model=Product, tags=["products"],
             responses={404: {"description": "No product has this SKU."},
                        422: {"description": "The SKU does not match the expected format."}})
    def read_product(sku: Annotated[str, PathParam(pattern=SKU_PATTERN)]):
        product = by_sku.get(sku)
        if product is None:
            raise StarletteHTTPException(404, "No product has this SKU.")
        return product

    return app


def main(argv=None):
    import uvicorn

    parser = argparse.ArgumentParser(description="Run the Inventory Service on 127.0.0.1.")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv)
    # Loopback only (ADR-0008): no option to bind other interfaces.
    uvicorn.run(create_app(), host=HOST, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
