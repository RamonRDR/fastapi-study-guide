from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Security fundamentals")
orders = {
    1: {"id": 1, "owner": "ana", "item": "USB-C cable", "supplier_cost_cents": 610},
    2: {"id": 2, "owner": "bruno", "item": "Desk lamp", "supplier_cost_cents": 4100},
}


class OrderOut(BaseModel):
    id: int
    item: str


def caller(x_demo_user: Annotated[str, Header()]) -> str:
    # Anyone can write this header. The next lessons replace it with a real identity.
    return x_demo_user


@app.get("/unsafe/orders/{order_id}")
def read_any_order(order_id: int):
    return orders[order_id] if order_id in orders else {}


@app.get("/orders/{order_id}")
def read_own_order(order_id: int, user: Annotated[str, Depends(caller)]) -> OrderOut:
    order = orders.get(order_id)
    if order is None or order["owner"] != user:
        raise HTTPException(404, "Order not found.")
    return OrderOut(**order)
