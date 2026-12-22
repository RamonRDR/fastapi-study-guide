from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Class and yield dependencies")
events = []


class ProductFilter:
    def __init__(self, category: str | None = None, in_stock: bool = False):
        self.category = category
        self.in_stock = in_stock


# With async, the closing runs right after the response is sent, before the next request.
async def stock_file():
    events.append("open")
    try:
        yield {"CBL-001": 120}
    finally:
        events.append("close")


@app.get("/products")
def list_products(filters: Annotated[ProductFilter, Depends()]):
    return {"category": filters.category, "inStock": filters.in_stock}


@app.get("/stock/{sku}")
def read_stock(sku: str, stock: Annotated[dict, Depends(stock_file)]):
    events.append("read " + sku)
    return {"sku": sku, "quantity": stock[sku]}


@app.get("/events")
def read_events():
    return events
