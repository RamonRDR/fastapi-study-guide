# Path Operation Parameters

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Path Operation Parameters category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## Path

Validates a value that comes in the path. A path parameter is always required, so it has no default.

Signature:

```text
Path(title=..., ge=..., le=..., pattern=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Path
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/shelves/{number}")
def read_shelf(number: Annotated[int, Path(ge=1, le=40)]):
    return {"shelf": number}


client = TestClient(app)
assert client.get("/shelves/7").json() == {"shelf": 7}
assert client.get("/shelves/41").status_code == 422
```

Lesson: [Validating Parameters with Path and Query](../../modules/m01/parameter-validation/README.md)

## Query

Validates a value of the query string. With a default value, the parameter is optional.

Signature:

```text
Query(alias=..., ge=..., le=..., max_length=..., deprecated=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products")
def list_products(limit: Annotated[int, Query(ge=1, le=100)] = 20):
    return {"limit": limit}


client = TestClient(app)
assert client.get("/products").json() == {"limit": 20}
assert client.get("/products?limit=0").status_code == 422
```

Lesson: [Query Parameters, Defaults and Optional Values](../../modules/m01/query-parameters/README.md)

## Query with a list

Receives a parameter that is repeated in the address. Without Query, FastAPI expects the list in the body.

Signature:

```text
Query()
```

```python
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products")
def list_products(tag: Annotated[list[str], Query()] = []):
    return tag


assert TestClient(app).get("/products?tag=usb&tag=cable").json() == ["usb", "cable"]
```

Lesson: [Validating Parameters with Path and Query](../../modules/m01/parameter-validation/README.md)

## Query with a model

Groups the query parameters in a Pydantic model. With `extra="forbid"`, an unknown parameter is refused.

Signature:

```text
Query()
```

```python
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Filters(BaseModel):
    model_config = {"extra": "forbid"}
    limit: int = 20
    low_stock: bool = False


@app.get("/products")
def list_products(filters: Annotated[Filters, Query()]):
    return filters


client = TestClient(app)
assert client.get("/products?low_stock=true").json() == {"limit": 20, "low_stock": True}
assert client.get("/products?colour=red").status_code == 422
```

Only in this reference. Related lesson: [Pydantic v2 Models](../../modules/m02/pydantic-basics/README.md)

## Body

Reads a single value from the JSON body. A Pydantic model does not need Body. With `embed=True`, the value comes inside a key.

Signature:

```text
Body(embed=..., examples=..., media_type=...)
```

```python
from typing import Annotated

from fastapi import Body, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.put("/stock/{sku}")
def change_stock(sku: str, quantity: Annotated[int, Body(ge=0, embed=True)]):
    return {sku: quantity}


assert TestClient(app).put("/stock/CBL-001", json={"quantity": 5}).json() == {"CBL-001": 5}
```

Lesson: [Receiving a Request Body](../../modules/m01/request-body-basics/README.md)

## Header

Reads a request header. The underscores of the name become hyphens: `x_request_id` reads `X-Request-ID`.

Signature:

```text
Header(alias=..., convert_underscores=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Header
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/echo")
def echo(x_request_id: Annotated[str | None, Header()] = None):
    return x_request_id


assert TestClient(app).get("/echo", headers={"X-Request-ID": "abc"}).json() == "abc"
```

Lesson: [Reading Headers and Cookies](../../modules/m01/headers-and-cookies/README.md)

## Cookie

Reads a cookie of the request. Anyone can change a cookie, so validate it like any other input.

Signature:

```text
Cookie(alias=...)
```

```python
from typing import Annotated, Literal

from fastapi import Cookie, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/theme")
def read_theme(theme: Annotated[Literal["light", "dark"], Cookie()] = "light"):
    return theme


assert TestClient(app).get("/theme").json() == "light"
assert TestClient(app, cookies={"theme": "dark"}).get("/theme").json() == "dark"
```

Lesson: [Reading Headers and Cookies](../../modules/m01/headers-and-cookies/README.md)

## Form

Reads a field of a form instead of JSON. It needs the package python-multipart.

Signature:

```text
Form(min_length=..., max_length=...)
```

```python
from typing import Annotated

from fastapi import FastAPI, Form
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/contact")
def contact(message: Annotated[str, Form(max_length=200)]):
    return {"received": message}


client = TestClient(app)
assert client.post("/contact", data={"message": "Hello"}).json() == {"received": "Hello"}
assert client.post("/contact", json={"message": "Hello"}).status_code == 422
```

Lesson: [The OAuth2 Password Flow](../../modules/m06/oauth2-password-flow/README.md)

## UploadFile

Receives a file sent in a form, without keeping a large file in memory. The name and the type come from the client: do not trust them.

Signature:

```text
UploadFile
```

```python
from fastapi import FastAPI, UploadFile
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/imports")
def import_products(file: UploadFile):
    return {"name": file.filename, "lines": len(file.file.read().splitlines())}


files = {"file": ("products.csv", b"sku\nCBL-001\n", "text/csv")}
assert TestClient(app).post("/imports", files=files).json() == {"name": "products.csv", "lines": 2}
```

Only in this reference. Related lesson: [Receiving a Request Body](../../modules/m01/request-body-basics/README.md)

## Request

Gives direct access to the request, for what the other parameters do not cover. What you read from it is not validated or documented.

Signature:

```text
Request
```

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/where")
def where(request: Request):
    return [request.method, request.url.path]


assert TestClient(app).get("/where").json() == ["GET", "/where"]
```

Lesson: [Reading Headers and Cookies](../../modules/m01/headers-and-cookies/README.md)

## Navigation

[Guide](../../README.md) · [Next: Pydantic Field Options](../pydantic-field-options/README.md)
