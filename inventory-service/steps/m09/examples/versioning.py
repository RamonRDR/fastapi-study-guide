from typing import Annotated, Literal

from fastapi import APIRouter, FastAPI, Header, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(title="Versioning")
MEDIA_TYPES = {"application/vnd.inventory.v1+json": 1, "application/vnd.inventory.v2+json": 2}


class ProductV1(BaseModel):
    sku: str
    price: float


class ProductV2(BaseModel):
    sku: str
    price_cents: int


# One rule and one piece of data; only the format of the answer has versions.
def product(version: int) -> ProductV1 | ProductV2:
    data = {"sku": "CBL-001", "price_cents": 1290}
    return ProductV2(**data) if version == 2 else ProductV1(sku=data["sku"], price=data["price_cents"] / 100)


v1, v2 = APIRouter(prefix="/v1"), APIRouter(prefix="/v2")


@v1.get("/product")
def by_path_v1() -> ProductV1:
    return product(1)


@v2.get("/product")
def by_path_v2() -> ProductV2:
    return product(2)


app.include_router(v1)
app.include_router(v2)


@app.get("/by-header")
def by_header(response: Response, x_api_version: Annotated[Literal["1", "2"], Header()] = "1") -> ProductV1 | ProductV2:
    response.headers["Vary"] = "X-API-Version"
    return product(int(x_api_version))


def quality(accept: str, media_type: str) -> float:
    """Return the q of the most specific range of Accept that includes the media type."""
    found, q = 0, 0.0
    for item in accept.lower().split(","):
        name, *parameters = (part.strip() for part in item.split(";"))
        level = {"*/*": 1, "application/*": 2, media_type: 3}.get(name, 0)
        if level > found:
            weights = [p[2:] for p in parameters if p.startswith("q=")]
            try:
                found, q = level, float(weights[0]) if weights else 1.0
            except ValueError:
                continue  # A range with an invalid weight is ignored.
    return q


@app.get("/by-media-type")
def by_media_type(accept: Annotated[str, Header()] = "*/*"):
    # On a tie, max keeps the first one: version 1, so old clients do not break.
    wanted = max(MEDIA_TYPES, key=lambda media_type: quality(accept, media_type))
    if quality(accept, wanted) <= 0:
        raise HTTPException(406, {"supported": list(MEDIA_TYPES)})
    body = product(MEDIA_TYPES[wanted]).model_dump_json()
    return Response(body, media_type=wanted, headers={"Vary": "Accept"})
