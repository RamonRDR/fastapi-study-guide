from contextlib import asynccontextmanager

from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("startup: loading products")
    app.state.products = {"CBL-001": 120}
    yield
    app.state.products.clear()
    print("shutdown: products released")


app = FastAPI(title="Lifespan", lifespan=lifespan)


@app.get("/products/{sku}")
def read_product(sku: str, request: Request):
    return {"sku": sku, "quantity": request.app.state.products.get(sku)}
