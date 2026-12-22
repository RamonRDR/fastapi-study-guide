from fastapi import HTTPException, Response
from main import create_app, load_products
from pydantic import BaseModel

app = create_app()
prices = {product.sku: product.priceCents for product in load_products()}


class PriceV1(BaseModel):
    sku: str
    price: float


class PriceV2(BaseModel):
    sku: str
    priceCents: int
    currency: str


def find(sku):
    if sku not in prices:
        raise HTTPException(404, "No product has this SKU.")
    return prices[sku]


@app.get("/v1/prices/{sku}", deprecated=True)
def read_price_v1(sku: str, response: Response) -> PriceV1:
    cents = find(sku)
    response.headers["Deprecation"] = "@1767225600"
    response.headers["Sunset"] = "Fri, 01 Jan 2027 00:00:00 GMT"
    response.headers["Link"] = f'</v2/prices/{sku}>; rel="successor-version"'
    return PriceV1(sku=sku, price=cents / 100)


@app.get("/v2/prices/{sku}")
def read_price_v2(sku: str) -> PriceV2:
    return PriceV2(sku=sku, priceCents=find(sku), currency="EUR")
