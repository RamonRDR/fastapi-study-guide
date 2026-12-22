# Códigos de estado y helpers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Códigos de estado y helpers por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## Status constants

Nombres para los números de estado. Son enteros, así que el nombre y el número son lo mismo.

Firma:

```text
status.HTTP_201_CREATED
```

```python
from fastapi import status

assert status.HTTP_201_CREATED == 201
assert status.HTTP_404_NOT_FOUND == 404
```

Lección: [Elegir códigos de estado](../../modules/m01/status-codes/README.es.md)

## HTTPStatus

La biblioteca estándar también tiene los números, con la frase oficial de cada uno.

Firma:

```text
HTTPStatus(value)
```

```python
from http import HTTPStatus

assert HTTPStatus(409).phrase == "Conflict"
assert HTTPStatus.NO_CONTENT == 204
```

Lección: [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)

## status_code in the route

Define el estado de una respuesta exitosa y lo documenta. El valor predeterminado es 200 para todos los métodos.

Firma:

```text
post(path, status_code=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/products", status_code=201)
def create_product():
    return {"sku": "CBL-001"}


assert TestClient(app).post("/products").status_code == 201
```

Lección: [Elegir códigos de estado](../../modules/m01/status-codes/README.es.md)

## response.status_code

Cambia el estado dentro de la ruta, por ejemplo cuando un PUT crea o reemplaza. El valor devuelto se sigue validando.

Firma:

```text
Response
```

```python
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient

app = FastAPI()
stock = {}


@app.put("/stock/{sku}")
def put_stock(sku: str, quantity: int, response: Response):
    response.status_code = 200 if sku in stock else 201
    stock[sku] = quantity
    return stock


client = TestClient(app)
assert client.put("/stock/CBL-001?quantity=1").status_code == 201
assert client.put("/stock/CBL-001?quantity=2").status_code == 200
```

Solo en esta referencia. Lección relacionada: [Elegir códigos de estado](../../modules/m01/status-codes/README.es.md)

## 204 without a body

Éxito sin cuerpo, común en DELETE. La ruta devuelve None, y el cliente no debe intentar leer JSON.

Firma:

```text
delete(path, status_code=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.delete("/products/{sku}", status_code=204)
def delete_product(sku: str) -> None:
    pass


response = TestClient(app).delete("/products/CBL-001")
assert (response.status_code, response.content) == (204, b"")
```

Lección: [Respuestas vacías y condicionales](../../modules/m04/conditional-responses/README.es.md)

## response.headers

Añade un header a la respuesta normal de la ruta, sin construir una respuesta.

Firma:

```text
Response
```

```python
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products")
def list_products(response: Response):
    response.headers["Cache-Control"] = "max-age=60"
    return []


assert TestClient(app).get("/products").headers["cache-control"] == "max-age=60"
```

Lección: [Headers de respuesta y Location](../../modules/m04/response-headers/README.es.md)

## response.set_cookie

Envía una cookie. Para una sesión, usa `httponly`, `secure` y `samesite`.

Firma:

```text
set_cookie(key, value, max_age=..., httponly=..., secure=..., samesite=...)
```

```python
from fastapi import Response

response = Response()
response.set_cookie("theme", "dark", max_age=3600, httponly=True, secure=True, samesite="lax")
cookie = response.headers["set-cookie"]
assert cookie.startswith("theme=dark")
assert "HttpOnly" in cookie and "Secure" in cookie
```

Lección: [Headers de respuesta y Location](../../modules/m04/response-headers/README.es.md)

## request.url_for

Construye la dirección de una ruta por su nombre, por ejemplo para `Location`. El host viene de la solicitud, así que usa solo la ruta cuando no confíes en él.

Firma:

```text
url_for(name)
```

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products/{sku}")
def read_product(sku: str, request: Request):
    return request.url_for("read_product", sku=sku).path


assert TestClient(app).get("/products/CBL-001").json() == "/products/CBL-001"
```

Solo en esta referencia. Lección relacionada: [Headers de respuesta y Location](../../modules/m04/response-headers/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Clases de respuesta](../response-classes/README.es.md) · [Siguiente: Excepciones y manejadores](../exceptions-and-handlers/README.es.md)
