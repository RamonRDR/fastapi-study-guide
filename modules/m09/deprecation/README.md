# Deprecation and Sunset

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Mark operations as deprecated and communicate a removal timeline

## Prerequisites

[API Versioning Strategies](../versioning-strategies/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Deprecated means: it still works, but do not use it in new code. Removal comes later, on a date that was announced.

There are signs for people and for programs. `deprecated=True` marks the operation in the document, and `/docs` shows it crossed out. The header `Deprecation` gives the date from which it is deprecated, `Sunset` the date after which it may stop, and `Link` with `successor-version` the new address.

A good plan has steps: publish the new version, announce the dates, measure who still uses the old one, talk to those clients, remove. After the removal, 410 explains that the address existed and is gone.

## Examples

Version 1 is deprecated, version 2 is the successor and version 0 was already removed. The dates are fictional:

The example is the file `inventory-service/steps/m09/examples/deprecation.py`:

```python
from datetime import datetime, timezone
from email.utils import format_datetime

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Response

app = FastAPI(title="Deprecation")
DEPRECATED = datetime(2030, 1, 31, tzinfo=timezone.utc)
SUNSET = datetime(2030, 7, 31, tzinfo=timezone.utc)


def announce(response: Response):
    response.headers["Deprecation"] = f"@{int(DEPRECATED.timestamp())}"
    response.headers["Sunset"] = format_datetime(SUNSET, usegmt=True)
    response.headers["Link"] = '</v2/product>; rel="successor-version"'


v1 = APIRouter(prefix="/v1", deprecated=True, dependencies=[Depends(announce)])


@v1.get("/product")
def old_product():
    return {"sku": "CBL-001", "price": 12.9}


@app.get("/v2/product")
def new_product():
    return {"sku": "CBL-001", "price_cents": 1290}


@app.get("/v0/product", include_in_schema=False)
def removed_product():
    raise HTTPException(410, "Version 0 was removed. Use /v2/product.")


@app.get("/deprecated-operations", include_in_schema=False)
def deprecated_operations():
    return [path for path, methods in app.openapi()["paths"].items() if methods["get"].get("deprecated")]


app.include_router(v1)
```

Run the example in one terminal:

```bash
python -m uvicorn deprecation:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/v1/product
curl http://127.0.0.1:8000/v2/product
curl -i http://127.0.0.1:8000/v0/product
curl http://127.0.0.1:8000/deprecated-operations
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
deprecation: @1896048000
sunset: Wed, 31 Jul 2030 00:00:00 GMT
link: </v2/product>; rel="successor-version"
{"sku":"CBL-001","price":12.9}

200 application/json
{"sku":"CBL-001","price_cents":1290}

410 application/json
{"detail":"Version 0 was removed. Use /v2/product."}

200 application/json
["/v1/product"]
```

Version 1 answered normally and announced its end in three headers. `Deprecation` uses the seconds since 1970 after an `@`, and `Sunset` uses the date format of HTTP. Version 0 answered 410, and the document marks only version 1.

## Common errors

Marking as deprecated without offering a replacement: the client has nowhere to go. Announcing without measuring: record the use by client before removing. `Sunset` before `Deprecation`: the dates must be in order.

## Safety

Until the removal, the old version continues to receive security corrections. Turn it off for a few minutes before the final date, with notice: this finds forgotten clients while there is still time.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Mark your version 1 with `deprecated=True` in the router and add the three headers with a dependency. Confirm with `curl -i` that version 2 does not have them.

## Summary

Announce with dates and a successor, measure the use, and only then remove.

## Navigation

[Guide](../../../README.md) · [Previous: API Versioning Strategies](../versioning-strategies/README.md) · [Next: GraphQL and WebSockets in Brief](../graphql-and-websockets/README.md)
