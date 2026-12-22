from decimal import Decimal

from fastapi import Response
from main import create_app, load_products
from pydantic import BaseModel

app = create_app()
products = load_products()


class Price(BaseModel):
    sku: str
    price: Decimal


@app.get("/price-list")
def price_list(response: Response) -> list[Price]:
    response.headers["Cache-Control"] = "max-age=300"
    # Decimal keeps the two digits: 1290 cents become 12.90, never 12.9.
    prices = [Price(sku=product.sku, price=Decimal(product.priceCents).scaleb(-2)) for product in products]
    return sorted(prices, key=lambda price: price.sku)
