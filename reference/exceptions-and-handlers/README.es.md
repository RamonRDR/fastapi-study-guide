# Excepciones y manejadores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Excepciones y manejadores por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## HTTPException

Detiene la ruta y envía un error. Usa `raise`, no `return`. `detail` puede ser cualquier valor JSON.

Firma:

```text
HTTPException(status_code, detail=..., headers=...)
```

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/products/{sku}")
def read_product(sku: str):
    raise HTTPException(404, "Product not found.")


response = TestClient(app).get("/products/XXX-999")
assert (response.status_code, response.json()) == (404, {"detail": "Product not found."})
```

Lección: [Lanzar HTTPException](../../modules/m04/http-exception/README.es.md)

## HTTPException with headers

Algunos errores necesitan un header: `WWW-Authenticate` en 401, `Retry-After` en 429 y 503.

Firma:

```text
HTTPException(status_code, headers=...)
```

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/busy")
def busy():
    raise HTTPException(503, "Try again later.", headers={"Retry-After": "30"})


assert TestClient(app).get("/busy").headers["retry-after"] == "30"
```

Lección: [La dependencia del usuario actual](../../modules/m06/current-user/README.es.md)

## exception_handler

Convierte una excepción de tu código en una respuesta, para que las reglas de negocio no conozcan HTTP.

Firma:

```text
exception_handler(exc_class_or_status_code)
```

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()


class NotEnoughStock(Exception):
    pass


@app.exception_handler(NotEnoughStock)
async def not_enough_stock(request: Request, exc: NotEnoughStock):
    return JSONResponse({"detail": "There is not enough stock."}, status_code=409)


@app.post("/exits")
def register_exit():
    raise NotEnoughStock


assert TestClient(app).post("/exits").status_code == 409
```

Lección: [Manejadores de excepciones personalizados](../../modules/m04/exception-handlers/README.es.md)

## RequestValidationError

Se lanza cuando la solicitud es inválida. Un manejador para ella cambia el formato de 422. No repitas el valor rechazado en la respuesta.

Firma:

```text
RequestValidationError(errors)
```

```python
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.exception_handler(RequestValidationError)
async def invalid(request: Request, exc: RequestValidationError):
    return JSONResponse([error["loc"][-1] for error in exc.errors()], status_code=422)


@app.get("/products")
def list_products(limit: int):
    return []


assert TestClient(app).get("/products?limit=x").json() == ["limit"]
```

Lección: [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)

## HTTPException of Starlette

Registra el manejador para esta clase para capturar también el 404 de una dirección desconocida y el 405, que FastAPI no lanza.

Firma:

```text
HTTPException(status_code, detail=...)
```

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from starlette.exceptions import HTTPException

app = FastAPI()


@app.exception_handler(HTTPException)
async def http_error(request: Request, exc: HTTPException):
    return JSONResponse({"error": exc.status_code}, status_code=exc.status_code, headers=exc.headers)


assert TestClient(app).get("/unknown").json() == {"error": 404}
```

Lección: [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)

## Handler for Exception

Da al último 500 un texto seguro. La excepción sigue llegando al servidor, que la registra en el log.

Firma:

```text
exception_handler(Exception)
```

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()


@app.exception_handler(Exception)
async def unexpected(request: Request, exc: Exception):
    return JSONResponse({"detail": "Unexpected error."}, status_code=500)


@app.get("/fail")
def fail():
    raise RuntimeError("private detail")


response = TestClient(app, raise_server_exceptions=False).get("/fail")
assert response.json() == {"detail": "Unexpected error."}
```

Lección: [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)

## responses

Documenta los errores de la operación. No los envía: la ruta todavía tiene que lanzar el error.

Firma:

```text
get(path, responses=...)
```

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/products/{sku}", responses={404: {"description": "Product not found."}})
def read_product(sku: str):
    return sku


responses = app.openapi()["paths"]["/products/{sku}"]["get"]["responses"]
assert list(responses) == ["200", "404", "422"]
```

Lección: [Documentar operaciones](../../modules/m09/documenting-operations/README.es.md)

## ResponseValidationError

Se lanza cuando la ruta devuelve datos que no coinciden con el modelo de respuesta. Es un error del servidor, así que el cliente recibe 500.

Firma:

```text
ResponseValidationError(errors)
```

```python
import pytest
from fastapi import FastAPI
from fastapi.exceptions import ResponseValidationError
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/count")
def count() -> int:
    return "many"


with pytest.raises(ResponseValidationError):
    TestClient(app).get("/count")
assert TestClient(app, raise_server_exceptions=False).get("/count").status_code == 500
```

Lección: [Filtrar la salida con response_model](../../modules/m02/response-model/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Códigos de estado y helpers](../status-helpers/README.es.md) · [Siguiente: Utilidades de seguridad](../security-utilities/README.es.md)
