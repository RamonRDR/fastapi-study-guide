from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/price")
def price():
    product = {"sku": "CBL-001", "priceCents": 1290}
    return {"price": product["price"]}
