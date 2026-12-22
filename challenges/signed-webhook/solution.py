import hashlib
import hmac
import os
from typing import Annotated

from fastapi import Header, HTTPException, Request
from main import create_app, load_products
from pydantic import BaseModel, Field, ValidationError

app = create_app()
stock = {product.sku: product.quantity for product in load_products()}


class StockEvent(BaseModel):
    sku: str
    quantity: int = Field(ge=0)


@app.post("/webhooks/stock", status_code=204)
async def receive_stock(request: Request, x_signature: Annotated[str, Header()] = "") -> None:
    # The signature covers the bytes that were sent, so check it before reading the JSON.
    body = await request.body()
    expected = "sha256=" + hmac.new(os.environ["WEBHOOK_SECRET"].encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(x_signature.encode(), expected.encode()):
        raise HTTPException(401, "The signature is not valid.", headers={"WWW-Authenticate": "Signature"})
    try:
        event = StockEvent.model_validate_json(body)
    except ValidationError:
        raise HTTPException(422, "The event is not valid.") from None
    if event.sku not in stock:
        raise HTTPException(404, "No product has this SKU.")
    stock[event.sku] = event.quantity


@app.get("/stock/{sku}")
def read_stock(sku: str) -> int:
    if sku not in stock:
        raise HTTPException(404, "No product has this SKU.")
    return stock[sku]
