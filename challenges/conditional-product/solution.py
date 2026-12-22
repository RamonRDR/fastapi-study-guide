from typing import Annotated

from fastapi import Header, HTTPException, Response
from main import Product, create_app, load_products

app = create_app()
by_sku = {product.sku: product for product in load_products()}


def matches(if_none_match, etag):
    if if_none_match is None:
        return False
    candidates = [value.strip().removeprefix("W/") for value in if_none_match.split(",")]
    return "*" in candidates or etag in candidates


@app.get("/catalog/{sku}", response_model=Product)
def read_catalog_product(sku: str, response: Response, if_none_match: Annotated[str | None, Header()] = None):
    product = by_sku.get(sku)
    if product is None:
        raise HTTPException(404, "No product has this SKU.")
    etag = f'"{product.sku}-{product.priceCents}-{product.quantity}"'
    if matches(if_none_match, etag):
        return Response(status_code=304, headers={"ETag": etag})
    response.headers["ETag"] = etag
    return product
