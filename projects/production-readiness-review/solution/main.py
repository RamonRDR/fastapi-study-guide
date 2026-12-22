import asyncio
import logging
import secrets
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

logger = logging.getLogger("inventory")


class NewProduct(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(ge=0, le=100000)


def create_app(environment: dict[str, str]) -> FastAPI:
    admin_key = environment.get("INVENTORY_ADMIN_KEY", "")
    if len(admin_key) < 32:
        raise RuntimeError("INVENTORY_ADMIN_KEY needs at least 32 characters.")
    origins = environment.get("INVENTORY_ALLOWED_ORIGINS", "").split()
    if "*" in origins:
        raise RuntimeError("INVENTORY_ALLOWED_ORIGINS needs exact origins.")
    engine = create_engine(environment.get("INVENTORY_DATABASE_URL", "sqlite:///inventory-review.db"))

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE IF NOT EXISTS product "
                                    "(sku TEXT PRIMARY KEY, name TEXT NOT NULL, quantity INTEGER NOT NULL)"))
        yield
        engine.dispose()

    app = FastAPI(title="Inventory Service", lifespan=lifespan)
    app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET", "POST"],
                       allow_headers=["X-Admin-Key"])

    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        response = await call_next(request)
        # Only the path: the query and the headers may carry private data.
        logger.info("%s %s %d", request.method, request.url.path, response.status_code)
        return response

    @app.exception_handler(Exception)
    async def unexpected(request: Request, error: Exception):
        logger.error("unexpected %s in %s %s", type(error).__name__, request.method, request.url.path)
        return JSONResponse({"detail": "Unexpected error. Try again later."}, status_code=500)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/ready")
    def ready():
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1 FROM product LIMIT 1"))
        except SQLAlchemyError:
            raise HTTPException(503, "The database is not available.") from None
        return {"status": "ready"}

    @app.get("/products")
    def list_products(search: Annotated[str, Query(max_length=80)] = "",
                      limit: Annotated[int, Query(ge=1, le=100)] = 20):
        statement = text("SELECT sku, name, quantity FROM product WHERE instr(lower(name), lower(:search)) > 0 "
                         "ORDER BY sku LIMIT :limit")
        with engine.connect() as connection:
            return [dict(row._mapping) for row in connection.execute(statement, {"search": search, "limit": limit})]

    @app.post("/products", status_code=201)
    def create_product(data: NewProduct, x_admin_key: Annotated[str, Header()] = ""):
        if not secrets.compare_digest(x_admin_key.encode(), admin_key.encode()):
            raise HTTPException(401, "Invalid key.", headers={"WWW-Authenticate": "ApiKey"})
        try:
            with engine.begin() as connection:
                connection.execute(text("INSERT INTO product (sku, name, quantity) VALUES (:sku, :name, :quantity)"),
                                   data.model_dump())
        except IntegrityError:
            raise HTTPException(409, "This SKU already exists.") from None
        return data

    @app.get("/supplier-prices")
    async def supplier_prices():
        await asyncio.sleep(0.5)  # It stands for a slow call to a supplier.
        return {"CBL-001": 1290}

    return app
