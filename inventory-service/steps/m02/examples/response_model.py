from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Response model")
row = {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290, "supplier_cost_cents": 700}


class ProductRead(BaseModel):
    sku: str
    name: str
    price_cents: int
    discount: int | None = None


@app.get("/raw")
def read_raw():
    return row


@app.get("/filtered", response_model=ProductRead)
def read_filtered():
    return row


@app.get("/compact", response_model=ProductRead, response_model_exclude_none=True)
def read_compact():
    return row


@app.get("/broken", response_model=ProductRead)
def read_broken():
    return {"sku": "CBL-001"}
