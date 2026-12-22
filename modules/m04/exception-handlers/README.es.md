# Manejadores de excepciones personalizados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar manejadores que convierten excepciones de dominio en respuestas consistentes

## Prerrequisitos

[Lanzar HTTPException](../http-exception/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

El código de negocio debe lanzar sus propias excepciones, que describen el problema y no hablan de HTTP. Un handler de excepción las traduce en una respuesta, en un solo lugar.

`@app.exception_handler(InventoryError)` registra la traducción para esa clase y para sus subclases. Aquí, cada subclase lleva el estado que le corresponde.

FastAPI elige el handler de la clase más cercana. Si hay uno para `NotEnoughStock` y otro para `InventoryError`, gana el más específico.

## Ejemplos

La función `take` no conoce HTTP, y la ruta no tiene `try`:

El ejemplo es el archivo `inventory-service/steps/m04/examples/exception_handlers.py`:

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Exception handlers")


class InventoryError(Exception):
    status_code = 400


class ProductNotFound(InventoryError):
    status_code = 404


class NotEnoughStock(InventoryError):
    status_code = 409


@app.exception_handler(InventoryError)
async def inventory_error(request: Request, exc: InventoryError):
    return JSONResponse({"error": type(exc).__name__, "message": str(exc)}, status_code=exc.status_code)


def take(sku: str, quantity: int) -> int:
    if quantity < 1:
        raise InventoryError("The quantity must be positive.")
    stock = {"CBL-001": 5}
    if sku not in stock:
        raise ProductNotFound(f"No product has the SKU {sku}.")
    if quantity > stock[sku]:
        raise NotEnoughStock(f"Only {stock[sku]} left.")
    return stock[sku] - quantity


@app.post("/products/{sku}/take")
def take_product(sku: str, quantity: int):
    return {"left": take(sku, quantity)}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn exception_handlers:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=2"
curl -i -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=9"
curl -i -X POST "http://127.0.0.1:8000/products/ZZZ-999/take?quantity=1"
curl -i -X POST "http://127.0.0.1:8000/products/CBL-001/take?quantity=-2"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"left":3}

409 application/json
{"error":"NotEnoughStock","message":"Only 5 left."}

404 application/json
{"error":"ProductNotFound","message":"No product has the SKU ZZZ-999."}

400 application/json
{"error":"InventoryError","message":"The quantity must be positive."}
```

Los tres fallos vinieron de excepciones distintas y salieron con el mismo formato, mediante un único handler. La cantidad negativa usó la clase base y su estado, 400.

## Errores comunes

Repetir `try` y `except` en cada ruta: para eso sirve el handler. Olvidar devolver una respuesta en el handler: el cliente recibe 500. Una excepción que sale de una tarea ejecutada después de la respuesta: el cliente ya recibió la respuesta, y ningún handler puede cambiarla.

## Seguridad

`str(exc)` llega al cliente, así que el mensaje de estas excepciones es un texto público. Las excepciones de bibliotecas pueden contener rutas y consultas: nunca envíes su texto.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Crea `InventoryError`, `ProductNotFound` y `DuplicateSku`, y un handler para la clase base. Sustituye las dos `HTTPException` de la lección anterior y confirma que los estados siguen iguales.

## Resumen

Tu código lanza excepciones del dominio, y un handler las convierte en HTTP.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Lanzar HTTPException](../http-exception/README.es.md) · [Siguiente: Un contrato de error consistente](../error-contract/README.es.md)
