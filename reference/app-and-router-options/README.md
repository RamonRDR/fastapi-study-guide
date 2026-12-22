# Application and Router Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Application and Router Options category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## title, version, summary

Describes the API in the document. `version` is the version of your API, not of OpenAPI.

Signature:

```text
FastAPI(title=..., version=..., summary=..., description=...)
```

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory", version="1.4.0", summary="Stock of a fictional store.")
assert app.openapi()["info"] == {"title": "Inventory", "summary": "Stock of a fictional store.", "version": "1.4.0"}
```

Lesson: [Customizing the OpenAPI Document](../../modules/m09/customizing-openapi/README.md)

## lifespan

Runs code before the first request and after the last one. In the tests, it runs only inside `with TestClient(app)`.

Signature:

```text
FastAPI(lifespan=...)
```

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.testclient import TestClient

events = []


@asynccontextmanager
async def lifespan(app: FastAPI):
    events.append("start")
    yield
    events.append("stop")


with TestClient(FastAPI(lifespan=lifespan)):
    assert events == ["start"]
assert events == ["start", "stop"]
```

Lesson: [Lifespan: Startup and Shutdown](../../modules/m03/lifespan/README.md)

## docs_url, redoc_url, openapi_url

Changes or turns off the documentation pages. Hiding them does not protect the routes.

Signature:

```text
FastAPI(docs_url=..., redoc_url=..., openapi_url=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

client = TestClient(FastAPI(docs_url="/help", redoc_url=None))
assert client.get("/help").status_code == 200
assert client.get("/docs").status_code == 404
assert client.get("/redoc").status_code == 404
```

Only in this reference. Related lesson: [Interactive Docs: Swagger UI and ReDoc](../../modules/m00/interactive-docs/README.md)

## APIRouter

Groups routes in another file. The prefix starts with a slash and does not end with one.

Signature:

```text
APIRouter(prefix=..., tags=..., dependencies=..., responses=..., deprecated=...)
```

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/{sku}")
def read_product(sku: str):
    return sku


app = FastAPI()
app.include_router(router)
assert TestClient(app).get("/products/CBL-001").json() == "CBL-001"
```

Lesson: [Organizing with APIRouter](../../modules/m03/routers/README.md)

## include_router

Adds the routes of the router to the application. Another prefix here is useful for versions.

Signature:

```text
include_router(router, prefix=..., tags=..., dependencies=...)
```

```python
from fastapi import APIRouter, FastAPI

router = APIRouter()


@router.get("/products")
def list_products():
    return []


app = FastAPI()
app.include_router(router, prefix="/v1")
app.include_router(router, prefix="/v2")
assert list(app.openapi()["paths"]) == ["/v1/products", "/v2/products"]
```

Lesson: [API Versioning Strategies](../../modules/m09/versioning-strategies/README.md)

## response_model

Validates, filters and documents the answer. The return type does the same; use the option when the types differ.

Signature:

```text
get(path, response_model=..., response_model_exclude_unset=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class ProductOut(BaseModel):
    sku: str


@app.get("/product", response_model=ProductOut)
def read_product():
    return {"sku": "CBL-001", "cost_cents": 700}


assert TestClient(app).get("/product").json() == {"sku": "CBL-001"}
```

Lesson: [Filtering Output with response_model](../../modules/m02/response-model/README.md)

## summary, description, tags

Describes the operation. Without them, FastAPI uses the name and the docstring of the function.

Signature:

```text
get(path, summary=..., description=..., tags=..., operation_id=...)
```

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/stock", tags=["stock"])
def read_stock():
    """Units of each product."""


operation = app.openapi()["paths"]["/stock"]["get"]
assert (operation["summary"], operation["description"]) == ("Read Stock", "Units of each product.")
```

Lesson: [Documenting Operations](../../modules/m09/documenting-operations/README.md)

## deprecated

Marks the operation in the document. It still works: announce the end also in the headers.

Signature:

```text
get(path, deprecated=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/old", deprecated=True)
def old():
    return "still works"


assert app.openapi()["paths"]["/old"]["get"]["deprecated"] is True
assert TestClient(app).get("/old").json() == "still works"
```

Lesson: [Deprecation and Sunset](../../modules/m09/deprecation/README.md)

## include_in_schema

Leaves a route out of the document. Anyone who knows the address can still call it.

Signature:

```text
get(path, include_in_schema=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/internal", include_in_schema=False)
def internal():
    return "visible to anyone"


assert app.openapi()["paths"] == {}
assert TestClient(app).get("/internal").status_code == 200
```

Lesson: [How FastAPI Generates OpenAPI](../../modules/m09/openapi-generation/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Security Utilities](../security-utilities/README.md) · [Next: Middleware](../middleware/README.md)
