# Dependencias de clase y dependencias con yield

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir dependencias de clase y dependencias con yield que liberan recursos

## Prerrequisitos

[Inyección de dependencias con Depends](../dependency-injection/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una clase también sirve como dependencia: FastAPI la llama para crear el objeto, y los argumentos de `__init__` se convierten en parámetros de la solicitud. Recibes atributos, que el editor completa, en lugar de claves de diccionario.

Con `Annotated[ProductFilter, Depends()]`, el tipo y la dependencia son lo mismo, así que no hace falta repetir el nombre.

Una función con `yield` tiene dos mitades. Lo que va antes se ejecuta antes de la ruta; el valor va a la ruta; lo que va después libera el recurso. Con `try` y `finally`, la liberación ocurre aunque la ruta falle.

## Ejemplos

Una clase de filtro y un recurso que se abre y se cierra, con una lista que registra el orden de los eventos:

El ejemplo es el archivo `inventory-service/steps/m03/examples/class_and_yield_dependencies.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Class and yield dependencies")
events = []


class ProductFilter:
    def __init__(self, category: str | None = None, in_stock: bool = False):
        self.category = category
        self.in_stock = in_stock


# With async, the closing runs right after the response is sent, before the next request.
async def stock_file():
    events.append("open")
    try:
        yield {"CBL-001": 120}
    finally:
        events.append("close")


@app.get("/products")
def list_products(filters: Annotated[ProductFilter, Depends()]):
    return {"category": filters.category, "inStock": filters.in_stock}


@app.get("/stock/{sku}")
def read_stock(sku: str, stock: Annotated[dict, Depends(stock_file)]):
    events.append("read " + sku)
    return {"sku": sku, "quantity": stock[sku]}


@app.get("/events")
def read_events():
    return events
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn class_and_yield_dependencies:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl "http://127.0.0.1:8000/products?category=cables&in_stock=true"
curl http://127.0.0.1:8000/stock/CBL-001
curl -i http://127.0.0.1:8000/stock/ZZZ-999
curl http://127.0.0.1:8000/events
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"category":"cables","inStock":true}

200 application/json
{"sku":"CBL-001","quantity":120}

500 text/plain
Internal Server Error

200 application/json
["open","read CBL-001","close","open","read ZZZ-999","close"]
```

La lista de eventos muestra open, read y close para la solicitud que funcionó y también para la que falló con 500. Esa es la garantía que quieres para archivos y sesiones de base de datos.

## Errores comunes

Omitir `finally`: cuando la ruta falla, la limpieza se salta. Usar `yield` dos veces: una dependencia entrega un solo valor. Tragarse la excepción en un `except` sin volver a lanzarla: el fallo desaparece del log.

## Seguridad

Un recurso que no se libera solo se nota bajo carga, cuando se acaban las conexiones. Abre y cierra siempre en la misma dependencia.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m03/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Convierte `page_options` en una clase `Page`, con los atributos `limit` y `offset`, y usa `Annotated[Page, Depends()]` en la ruta.

## Resumen

Las clases agrupan parámetros; `yield` con `finally` abre antes y siempre cierra después.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Inyección de dependencias con Depends](../dependency-injection/README.es.md) · [Siguiente: Subdependencias, caché y alias con Annotated](../sub-dependencies/README.es.md)
