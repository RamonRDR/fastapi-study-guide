from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="HTTPException")
products = {"CBL-001": 0}


@app.get("/products/{sku}")
def read_product(sku: str):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return {"sku": sku, "quantity": products[sku]}


@app.post("/products/{sku}/reservations", status_code=status.HTTP_201_CREATED)
def reserve(sku: str):
    if products.get(sku, 0) == 0:
        raise HTTPException(status.HTTP_409_CONFLICT, {"code": "out_of_stock", "sku": sku})
    return {"reserved": sku}


@app.get("/reports")
def read_report():
    raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "The report is being prepared.",
                        headers={"Retry-After": "30"})
