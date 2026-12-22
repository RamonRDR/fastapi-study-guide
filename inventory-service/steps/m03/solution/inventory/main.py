from contextlib import asynccontextmanager

from fastapi import FastAPI

from inventory import products
from inventory.repository import ProductRepository
from inventory.settings import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.repository = ProductRepository.with_sample_data()
    yield
    app.state.repository.clear()


app = FastAPI(title=get_settings().service_name, version="0.0.4", lifespan=lifespan)
app.include_router(products.router)


@app.get("/health", tags=["service"])
def health():
    return {"status": "ok"}
