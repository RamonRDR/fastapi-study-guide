from threading import Lock
from typing import Annotated

from fastapi import Header, HTTPException, Response
from main import create_app, load_products
from pydantic import BaseModel, Field

app = create_app()
stock = {product.sku: product.quantity for product in load_products()}
answers = {}
lock = Lock()


class OrderIn(BaseModel):
    sku: str
    quantity: int = Field(ge=1)


class Order(OrderIn):
    id: int


@app.post("/orders", status_code=201)
def create_order(data: OrderIn, response: Response,
                 idempotency_key: Annotated[str, Header(min_length=1, max_length=64)]) -> Order:
    # The lock protects one process. With several workers, the key goes to a table with a unique constraint.
    with lock:
        if idempotency_key in answers:
            saved_data, order = answers[idempotency_key]
            if saved_data != data:
                raise HTTPException(409, "This key was used with another order.")
            response.headers["Idempotent-Replayed"] = "true"
            return order
        if data.sku not in stock:
            raise HTTPException(404, "No product has this SKU.")
        if stock[data.sku] < data.quantity:
            raise HTTPException(409, "There is not enough stock.")
        stock[data.sku] -= data.quantity
        order = Order(id=len(answers) + 1, **data.model_dump())
        answers[idempotency_key] = (data, order)
        return order


@app.get("/stock/{sku}")
def read_stock(sku: str) -> int:
    if sku not in stock:
        raise HTTPException(404, "No product has this SKU.")
    return stock[sku]
