# Dependency Patterns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Dependency Patterns category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## Depends

Calls a function before the route and gives its result to the route. The parameters of the function are read from the request.

Signature:

```text
Depends(dependency, use_cache=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def page(limit: int = 20, offset: int = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page)]):
    return page


assert TestClient(app).get("/products?offset=40").json() == {"limit": 20, "offset": 40}
```

Lesson: [Dependency Injection with Depends](../../modules/m03/dependency-injection/README.md)

## Annotated alias

Gives a name to a type with its dependency, so that the routes do not repeat it.

Signature:

```text
Annotated[Type, Depends(function)]
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def get_warehouse() -> str:
    return "main"


Warehouse = Annotated[str, Depends(get_warehouse)]


@app.get("/warehouse")
def read_warehouse(warehouse: Warehouse):
    return warehouse


assert TestClient(app).get("/warehouse").json() == "main"
```

Lesson: [Sub-dependencies, Caching and Annotated Aliases](../../modules/m03/sub-dependencies/README.md)

## Dependency with yield

Opens a resource before the route and closes it after, even when there is an error. Use `finally` for the closing.

Signature:

```text
yield resource
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
events = []


def get_connection():
    events.append("open")
    try:
        yield "connection"
    finally:
        events.append("close")


@app.get("/stock")
def read_stock(connection: Annotated[str, Depends(get_connection)]):
    events.append("route")


TestClient(app).get("/stock")
assert events == ["open", "route", "close"]
```

Lesson: [Class Dependencies and Dependencies with yield](../../modules/m03/class-and-yield-dependencies/README.md)

## Class as a dependency

Creates an object of the class for each request. With empty parentheses, FastAPI uses the type of the parameter.

Signature:

```text
Depends()
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


class Page:
    def __init__(self, number: int = 1, size: int = 20):
        self.offset = (number - 1) * size


@app.get("/products")
def list_products(page: Annotated[Page, Depends()]):
    return page.offset


assert TestClient(app).get("/products?number=3").json() == 40
```

Lesson: [Class Dependencies and Dependencies with yield](../../modules/m03/class-and-yield-dependencies/README.md)

## Dependency with settings

A function that receives a setting and returns the dependency. The same rule then works with different values.

Signature:

```text
Depends(factory(value))
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def require_version(minimum: int):
    def check(x_client_version: Annotated[int, Header()]):
        if x_client_version < minimum:
            raise HTTPException(426, "Update the client.")

    return check


@app.get("/report", dependencies=[Depends(require_version(2))])
def read_report():
    return "ok"


client = TestClient(app)
assert client.get("/report", headers={"X-Client-Version": "2"}).json() == "ok"
assert client.get("/report", headers={"X-Client-Version": "1"}).status_code == 426
```

Lesson: [Scopes and Role-Based Authorization](../../modules/m06/scopes-and-roles/README.md)

## dependencies in the route or router

Runs a dependency for all the routes of the router, when the routes do not need its result.

Signature:

```text
APIRouter(dependencies=[Depends(function)])
```

```python
from fastapi import APIRouter, Depends, FastAPI
from fastapi.testclient import TestClient

calls = []
router = APIRouter(prefix="/stock", dependencies=[Depends(lambda: calls.append("checked"))])


@router.get("")
def read_stock():
    return []


app = FastAPI()
app.include_router(router)
assert TestClient(app).get("/stock").json() == []
assert calls == ["checked"]
```

Lesson: [Organizing with APIRouter](../../modules/m03/routers/README.md)

## Cache of the dependency

In one request, the same dependency runs only once, even when used in many places. `use_cache=False` runs it each time.

Signature:

```text
Depends(dependency, use_cache=False)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
calls = []


def number():
    calls.append(1)
    return len(calls)


@app.get("/cached")
def cached(a: Annotated[int, Depends(number)], b: Annotated[int, Depends(number)]):
    return [a, b]


@app.get("/fresh")
def fresh(a: Annotated[int, Depends(number)], b: Annotated[int, Depends(number, use_cache=False)]):
    return [a, b]


client = TestClient(app)
assert client.get("/cached").json() == [1, 1]
assert client.get("/fresh").json() == [2, 3]
```

Lesson: [Sub-dependencies, Caching and Annotated Aliases](../../modules/m03/sub-dependencies/README.md)

## Settings with lru_cache

Reads the settings once and shares the object. In the tests, clean the cache or replace the dependency.

Signature:

```text
lru_cache
```

```python
import os
from functools import lru_cache


@lru_cache
def get_settings():
    return {"page_size": int(os.environ.get("INVENTORY_PAGE_SIZE", "20"))}


assert get_settings() is get_settings()
get_settings.cache_clear()
```

Lesson: [Settings and Environment Variables](../../modules/m03/settings/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Pydantic Field Options](../pydantic-field-options/README.md) · [Next: Response Classes](../response-classes/README.md)
