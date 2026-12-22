from threading import Lock
from typing import Annotated

from fastapi import Header, HTTPException, Response
from main import create_app, load_products
from pydantic import BaseModel, Field

app = create_app()
stock = {product.sku: (1, product.quantity) for product in load_products()}  # SKU: (version, quantity)
lock = Lock()


class Quantity(BaseModel):
    quantity: int = Field(ge=0)


def find(sku):
    if sku not in stock:
        raise HTTPException(404, "No product has this SKU.")
    return stock[sku]


@app.get("/stock/{sku}")
def read_stock(sku: str, response: Response) -> Quantity:
    version, quantity = find(sku)
    response.headers["ETag"] = f'"{version}"'
    return Quantity(quantity=quantity)


@app.put("/stock/{sku}")
def change_stock(sku: str, data: Quantity, response: Response,
                 if_match: Annotated[str | None, Header()] = None) -> Quantity:
    # Compare and change inside the lock. In a database, both go in the WHERE of one UPDATE.
    with lock:
        version, _ = find(sku)
        if if_match is None:
            raise HTTPException(428, "Send If-Match with the version that you read.")
        if if_match != f'"{version}"':
            raise HTTPException(412, "The stock changed. Read it again.")
        stock[sku] = (version + 1, data.quantity)
    response.headers["ETag"] = f'"{version + 1}"'
    return data
