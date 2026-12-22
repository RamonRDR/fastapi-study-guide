# Lanzar HTTPException

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Lanzar HTTPException con el estado, el detail y los headers correctos

## Prerrequisitos

[Separar rutas, servicios y repositorios](../../m03/service-layer/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

`HTTPException` termina la solicitud con un estado y una explicación. Se lanza, no se devuelve: el código posterior no se ejecuta, a cualquier profundidad de funciones.

El segundo argumento, `detail`, va al cuerpo. Puede ser un texto o una estructura, como un diccionario, útil cuando el programa del cliente debe reaccionar a un código.

Algunos estados piden un header. 503 y 429 pueden decir cuándo reintentar, con `Retry-After`; 401 dice cómo autenticarse, con `WWW-Authenticate`. El argumento `headers` los añade.

## Ejemplos

Tres fallos: algo que no existe, un conflicto con el estado actual y un problema temporal:

El ejemplo es el archivo `inventory-service/steps/m04/examples/http_exception.py`:

```python
from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="HTTPException")
products = {"CBL-001": 0}


@app.get("/products/{sku}")
def read_product(sku: str):
    if sku not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    return {"sku": sku, "quantity": products[sku]}


@app.post("/products/{sku}/reservations", status_code=status.HTTP_201_CREATED)
def reserve(sku: str):
    if products.get(sku, 0) == 0:
        raise HTTPException(status.HTTP_409_CONFLICT, {"code": "out_of_stock", "sku": sku})
    return {"reserved": sku}


@app.get("/reports")
def read_report():
    raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "The report is being prepared.",
                        headers={"Retry-After": "30"})
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn http_exception:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/products/ZZZ-999
curl -i -X POST http://127.0.0.1:8000/products/CBL-001/reservations
curl -i http://127.0.0.1:8000/reports
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
404 application/json
{"detail":"Product not found."}

409 application/json
{"detail":{"code":"out_of_stock","sku":"CBL-001"}}

503 application/json
retry-after: 30
{"detail":"The report is being prepared."}
```

404 para un producto ausente, 409 porque la reserva entra en conflicto con un inventario en cero, y 503 con el header que sugiere esperar 30 segundos.

## Errores comunes

Escribir `return HTTPException(...)`: el cliente recibe 200 o un error interno, así que usa `raise`. Un `except Exception` amplio alrededor de la ruta: también captura tu HTTPException. Un 400 para todo: el cliente no sabe qué hacer.

## Seguridad

Di qué ocurrió, no cómo funciona por dentro. Cuando incluso la existencia de un recurso es privada, responde 404 en lugar de 403.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Comprueba que la aplicación responde:

```bash
curl http://127.0.0.1:8000/health
```

Pide un producto que no existe y mira el 500. Haz que GET /products/{sku} responda 404 y que POST /products responda 409 para un SKU repetido, ambos con `HTTPException`.

## Resumen

`raise HTTPException` con el estado que le dice al cliente qué hacer, un `detail` claro y, cuando ayude, headers.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Manejadores de excepciones personalizados](../exception-handlers/README.es.md)
