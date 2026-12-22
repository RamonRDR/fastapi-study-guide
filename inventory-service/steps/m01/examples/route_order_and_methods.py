from fastapi import FastAPI

app = FastAPI(title="Route order")
stock = {"CBL-001": 120}


# Wrong order: the first route also matches /drafts/latest.
@app.get("/drafts/{name}")
def read_draft(name: str):
    return {"route": "read_draft", "name": name}


@app.get("/drafts/latest")
def latest_draft():
    return {"route": "latest_draft"}


# Right order: the fixed path comes first.
@app.get("/products/latest")
def latest_product():
    return {"route": "latest_product"}


@app.get("/products/{sku}")
def read_product(sku: str):
    return {"route": "read_product", "sku": sku}


@app.put("/stock/{sku}")
def set_stock(sku: str, quantity: int):
    stock[sku] = quantity
    return {"sku": sku, "quantity": stock[sku]}


@app.post("/stock/{sku}/arrivals")
def add_arrival(sku: str, quantity: int):
    stock[sku] = stock.get(sku, 0) + quantity
    return {"sku": sku, "quantity": stock[sku]}
