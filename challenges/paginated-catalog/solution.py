from typing import Annotated

from fastapi import Query, Response
from main import create_app, load_products
from pydantic import BaseModel

app = create_app()
skus = sorted(product.sku for product in load_products())


class Page(BaseModel):
    items: list[str]
    total: int


@app.get("/catalog")
def list_catalog(response: Response, offset: Annotated[int, Query(ge=0)] = 0,
                 limit: Annotated[int, Query(ge=1, le=5)] = 2) -> Page:
    following = offset + limit
    if following < len(skus):
        response.headers["Link"] = f'</catalog?offset={following}&limit={limit}>; rel="next"'
    return Page(items=skus[offset:following], total=len(skus))
