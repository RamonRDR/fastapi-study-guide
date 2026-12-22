"""An application that works, but is not ready for production. Review it before you change it."""
import logging
import time

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy import create_engine, text

ADMIN_KEY = "practice-admin-key-of-the-fictional-store"
logger = logging.getLogger("inventory")


class NewProduct(BaseModel):
    sku: str
    name: str
    quantity: int


def create_app(environment: dict[str, str]) -> FastAPI:
    app = FastAPI(title="Inventory Service", debug=True)
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                       allow_methods=["*"], allow_headers=["*"])
    engine = create_engine(environment.get("INVENTORY_DATABASE_URL", "sqlite:///inventory-review.db"))
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE IF NOT EXISTS product (sku TEXT PRIMARY KEY, name TEXT, quantity INTEGER)"))

    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        logger.info("%s %s headers=%s", request.method, request.url, dict(request.headers))
        return await call_next(request)

    @app.exception_handler(Exception)
    async def unexpected(request: Request, error: Exception):
        return JSONResponse({"detail": repr(error)}, status_code=500)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/products")
    def list_products(search: str = "", limit: int = 1000000):
        with engine.connect() as connection:
            rows = connection.execute(text(f"SELECT * FROM product WHERE name LIKE '%{search}%' LIMIT {limit}"))
            return [dict(row._mapping) for row in rows]

    @app.post("/products", status_code=201)
    def create_product(data: NewProduct, x_admin_key: str = Header()):
        if x_admin_key != ADMIN_KEY:
            raise HTTPException(401, "Invalid key.")
        with engine.begin() as connection:
            connection.execute(text("INSERT INTO product VALUES (:sku, :name, :quantity)"), data.model_dump())
        return data

    @app.get("/supplier-prices")
    async def supplier_prices():
        time.sleep(0.5)  # It stands for a slow call to a supplier.
        return {"CBL-001": 1290}

    return app
