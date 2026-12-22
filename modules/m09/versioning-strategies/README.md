# API Versioning Strategies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare path, header and media type versioning and choose one for the service

## Prerequisites

[Reviewing a Contract Change](../contract-review/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A new version is needed only for a breaking change. Compatible changes enter the current version. Each version kept alive has a cost: tests, documentation and corrections.

In the path, `/v2/product` is easy to see, to test and to record in the log. In a header, the address stays the same, but the version is hidden. In the media type, with `Accept`, it is the format of each answer that has a version; it is the most precise and the most difficult to use.

For most services, use the path, with the major version only. Whatever the choice, keep one single rule and one single piece of data, and change only the input and output models.

## Examples

The same product in the three strategies:

The example is the file `inventory-service/steps/m09/examples/versioning.py`:

```python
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
```

Run the example in one terminal:

```bash
python -m uvicorn versioning:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/v1/product
curl http://127.0.0.1:8000/v2/product
curl -i http://127.0.0.1:8000/by-header -H "X-API-Version: 2"
curl http://127.0.0.1:8000/by-header
curl -i http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v2+json"
curl http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v1+json;q=0.5, application/vnd.inventory.v2+json"
curl http://127.0.0.1:8000/by-media-type -H "Accept: application/*"
curl http://127.0.0.1:8000/by-media-type -H "Accept: */*, application/vnd.inventory.v1+json;q=0"
curl -i http://127.0.0.1:8000/by-media-type -H "Accept: application/vnd.inventory.v3+json"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"sku":"CBL-001","price":12.9}

200 application/json
{"sku":"CBL-001","price_cents":1290}

200 application/json
vary: X-API-Version
{"sku":"CBL-001","price_cents":1290}

200 application/json
{"sku":"CBL-001","price":12.9}

200 application/vnd.inventory.v2+json
vary: Accept
{"sku":"CBL-001","price_cents":1290}

200 application/vnd.inventory.v2+json
{"sku":"CBL-001","price_cents":1290}

200 application/vnd.inventory.v1+json
{"sku":"CBL-001","price":12.9}

200 application/vnd.inventory.v2+json
{"sku":"CBL-001","price_cents":1290}

406 application/json
{"detail":{"supported":["application/vnd.inventory.v1+json","application/vnd.inventory.v2+json"]}}
```

Version 1 gives the price in float and version 2 in cents. In the header, without a value, the answer was version 1, so old clients did not break. `Vary` tells the caches that the answer depends on that header. With two media types in `Accept`, the weight `q` decided; with `application/*`, both were equal and version 1 answered. An unknown media type received 406 with the list of the accepted ones.

## Common errors

Copying the entire application for the new version: corrections reach only one of the copies. Using the newest version as the default: a client that does not choose breaks on the day of the change. A new version for each small change: nobody follows.

## Safety

The old version needs the same protections as the new one. Attackers look for old addresses with old rules.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Leave the current addresses as version 1 and create a router with the prefix `/v2`, whose model has `price_cents`. Both must use the same dictionary of products.

## Summary

Version only what breaks, prefer the path, and keep one rule for all versions.

## Navigation

[Guide](../../../README.md) · [Previous: Reviewing a Contract Change](../contract-review/README.md) · [Next: Deprecation and Sunset](../deprecation/README.md)
