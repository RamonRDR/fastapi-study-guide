from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Validation errors")


class Item(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    customer: str
    items: list[Item]


@app.post("/stores/{store_id}/orders")
def create_order(store_id: int, order: Order, urgent: bool = False):
    return {"accepted": True}
