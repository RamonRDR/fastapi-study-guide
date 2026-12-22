from typing import Annotated

from fastapi import Depends, FastAPI, Query

app = FastAPI(title="Dependency injection")


def page_options(limit: Annotated[int, Query(ge=1, le=50)] = 10, offset: Annotated[int, Query(ge=0)] = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "products", "page": page}


@app.get("/orders")
def list_orders(page: Annotated[dict, Depends(page_options)]):
    return {"resource": "orders", "page": page}
