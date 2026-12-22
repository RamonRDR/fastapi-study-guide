from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Orders")


class Item(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    quantity: int = Field(ge=1)
    unit_price_cents: int = Field(ge=0)


class Order(BaseModel):
    customer: str = Field(min_length=1)
    items: list[Item] = Field(min_length=1)


@app.post("/order-totals")
def total(order: Order):
    return {"total_cents": sum(item.quantity * item.unit_price_cents for item in order.items)}
