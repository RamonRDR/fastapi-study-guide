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
