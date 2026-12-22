from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.2")

products = {
    "CBL-001": {"sku": "CBL-001", "name": "USB-C cable 1 m", "category": "cables", "priceCents": 1290, "quantity": 120},
    "LMP-001": {"sku": "LMP-001", "name": "Desk lamp", "category": "lighting", "priceCents": 8990, "quantity": 15},
}


@app.get("/health")
def health():
    return {"status": "ok"}


# Each M01 lesson asks you to add something here.
