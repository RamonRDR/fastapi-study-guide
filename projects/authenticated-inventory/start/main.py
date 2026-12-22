from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Authenticated inventory")
stock = {"CBL-001": 120, "LMP-001": 25}


class StockChange(BaseModel):
    quantity: int = Field(ge=0, le=100000)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/stock")
def read_stock():
    return stock


@app.put("/stock/{sku}")
def change_stock(sku: str, change: StockChange):
    if sku not in stock:
        raise HTTPException(404, "Product not found.")
    stock[sku] = change.quantity
    return {"sku": sku, "quantity": change.quantity}


# Everybody can read and change the stock. Create POST /token and protect the routes.
