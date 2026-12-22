# Parámetros de path operations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Parámetros de path operations por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## Path

Valida un valor que viene en la ruta. Un path parameter es siempre obligatorio, así que no tiene valor predeterminado.

Firma:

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

Lección: [Validar parámetros con Path y Query](../../modules/m01/parameter-validation/README.es.md)

## Query

Valida un valor de la query string. Con un valor predeterminado, el parámetro es opcional.

Firma:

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

Lección: [Parámetros de query, valores por defecto y opcionales](../../modules/m01/query-parameters/README.es.md)

## Query with a list

Recibe un parámetro repetido en la dirección. Sin Query, FastAPI espera la lista en el cuerpo.

Firma:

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

Lección: [Validar parámetros con Path y Query](../../modules/m01/parameter-validation/README.es.md)

## Query with a model

Agrupa los query parameters en un modelo de Pydantic. Con `extra="forbid"`, un parámetro desconocido se rechaza.

Firma:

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

Solo en esta referencia. Lección relacionada: [Modelos de Pydantic v2](../../modules/m02/pydantic-basics/README.es.md)

## Body

Lee un solo valor del cuerpo JSON. Un modelo de Pydantic no necesita Body. Con `embed=True`, el valor viene dentro de una clave.

Firma:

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

Lección: [Recibir un cuerpo de solicitud](../../modules/m01/request-body-basics/README.es.md)

## Header

Lee un header de la solicitud. Los guiones bajos del nombre se convierten en guiones: `x_request_id` lee `X-Request-ID`.

Firma:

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

Lección: [Leer headers y cookies](../../modules/m01/headers-and-cookies/README.es.md)

## Cookie

Lee una cookie de la solicitud. Cualquier persona puede cambiar una cookie, así que valídala como cualquier otra entrada.

Firma:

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

Lección: [Leer headers y cookies](../../modules/m01/headers-and-cookies/README.es.md)

## Form

Lee un campo de formulario en lugar de JSON. Necesita el paquete python-multipart.

Firma:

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

Lección: [El flujo OAuth2 password](../../modules/m06/oauth2-password-flow/README.es.md)

## UploadFile

Recibe un archivo enviado en un formulario, sin mantener un archivo grande en memoria. El nombre y el tipo vienen del cliente: no confíes en ellos.

Firma:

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

Solo en esta referencia. Lección relacionada: [Recibir un cuerpo de solicitud](../../modules/m01/request-body-basics/README.es.md)

## Request

Da acceso directo a la solicitud, para lo que los otros parámetros no cubren. Lo que lees de ella no se valida ni se documenta.

Firma:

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

Lección: [Leer headers y cookies](../../modules/m01/headers-and-cookies/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Opciones de campos de Pydantic](../pydantic-field-options/README.es.md)
