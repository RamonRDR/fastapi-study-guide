# Un contrato de error consistente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir un único formato de error para 404, 409, 422 y 500 y aplicarlo a todas las rutas

## Prerrequisitos

[Manejadores de excepciones personalizados](../exception-handlers/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Por defecto, una API tiene varios formatos de error: un texto en `detail`, una lista en `detail` para el 422 y texto simple para el 500. El cliente necesita un código para cada uno. Un contrato fija un solo formato.

Problem Details, de la RFC 9457, es un formato listo: `type`, `title`, `status` y `detail`, con el media type application/problem+json. Puedes añadir campos, como `errors` para la validación.

Tres handlers lo cubren todo. El de la `HTTPException` de Starlette incluye rutas desconocidas y métodos incorrectos; el de `RequestValidationError` trata el 422; el de `Exception` trata lo que nadie esperaba.

## Ejemplos

La función `problem` es el único lugar que construye un error:

El ejemplo es el archivo `inventory-service/steps/m04/examples/error_contract.py`:

```python
from http import HTTPStatus

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI(title="Error contract")


class ProblemResponse(JSONResponse):
    media_type = "application/problem+json"


def problem(status: int, detail: str, headers=None, **extra) -> ProblemResponse:
    # Older Python versions still use the previous name of 422.
    title = "Unprocessable Content" if status == 422 else HTTPStatus(status).phrase
    body = {"type": "about:blank", "title": title, "status": status, "detail": detail, **extra}
    return ProblemResponse(body, status_code=status, headers=headers)


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return problem(exc.status_code, str(exc.detail), headers=exc.headers)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    errors = [{"loc": list(error["loc"]), "type": error["type"]} for error in exc.errors()]
    return problem(422, "The request has invalid data.", errors=errors)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, exc: Exception):
    return problem(500, "Unexpected error. Try again later.")


@app.get("/products/{product_id}")
def read_product(product_id: int):
    if product_id == 99:
        raise RuntimeError("database password is wrong")
    if product_id != 1:
        raise HTTPException(404, "Product not found.")
    return {"id": 1, "name": "USB-C cable 1 m"}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn error_contract:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products/1
curl -i http://127.0.0.1:8000/products/2
curl -i http://127.0.0.1:8000/products/abc
curl -i -X DELETE http://127.0.0.1:8000/products/1
curl -i http://127.0.0.1:8000/products/99
curl -i http://127.0.0.1:8000/nowhere
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"id":1,"name":"USB-C cable 1 m"}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"Product not found."}

422 application/problem+json
{"type":"about:blank","title":"Unprocessable Content","status":422,"detail":"The request has invalid data.","errors":[{"loc":["path","product_id"],"type":"int_parsing"}]}

405 application/problem+json
allow: GET
{"type":"about:blank","title":"Method Not Allowed","status":405,"detail":"Method Not Allowed"}

500 application/problem+json
{"type":"about:blank","title":"Internal Server Error","status":500,"detail":"Unexpected error. Try again later."}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"Not Found"}
```

Seis situaciones, un formato. En el producto 99, el motivo real quedó en la terminal del servidor, con el traceback, y el cliente recibió un texto neutro. El 405 conservó el header `allow`.

## Errores comunes

Registrar el handler de la `HTTPException` de FastAPI en lugar de la de Starlette: las rutas desconocidas conservan el formato por defecto. Olvidar `headers=exc.headers`: Allow y Retry-After desaparecen. Un handler de `Exception` que oculta el error sin log: aquí el servidor sigue registrando el traceback.

## Seguridad

Este handler de validación envía solo `loc` y `type`. El predeterminado también repite en `input` el valor recibido, que podría ser una contraseña.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Lleva la función `problem` y los tres handlers a tu aplicación y haz que el handler de `InventoryError` también la use. Prueba 404, 405, 409 y 422 y compara el media type de cada uno.

## Resumen

Una función construye los errores, pocos handlers la llaman, y el cliente aprende un solo formato.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Manejadores de excepciones personalizados](../exception-handlers/README.es.md) · [Siguiente: Clases de respuesta y media types](../response-classes/README.es.md)
