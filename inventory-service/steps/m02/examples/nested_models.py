from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Nested models")


class Address(BaseModel):
    city: str
    street: str


class OrderItem(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    deliver_to: Address
    items: list[OrderItem] = Field(min_length=1)
    labels: dict[str, str] = {}


@app.post("/orders")
def create_order(order: Order):
    units = sum(item.quantity for item in order.items)
    return {"city": order.deliver_to.city, "units": units, "labels": order.labels}
