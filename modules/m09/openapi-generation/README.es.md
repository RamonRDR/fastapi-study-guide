# Cómo FastAPI genera OpenAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir cómo rutas, modelos y parámetros se convierten en el documento OpenAPI 3.1

## Prerrequisitos

[Workers, concurrencia y límites](../../m08/workers-and-concurrency/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

OpenAPI es un documento estándar que describe una API HTTP: rutas, parámetros, cuerpos, respuestas y seguridad. FastAPI lo crea a partir de tu código, en la versión 3.1, y lo sirve en `/openapi.json`. Las páginas `/docs` y `/redoc` solo leen ese documento.

Cada parte tiene un origen. El decorador da la ruta y el método. La función da el nombre de la operación y, con su docstring, la descripción. Los tipos de los parámetros y sus límites se convierten en JSON Schema, y el tipo de retorno se convierte en el modelo de la respuesta.

Los modelos van a `components/schemas`, y las operaciones apuntan a ellos con `$ref`. El documento se crea en el primer uso y se guarda en memoria.

## Ejemplos

La ruta `/explained` muestra las partes principales del documento que FastAPI creó para la otra ruta:

El ejemplo es el archivo `inventory-service/steps/m09/examples/generation.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI(title="OpenAPI generation", version="1.0.0")


class StockOut(BaseModel):
    sku: str
    quantity: int = Field(ge=0, description="Units on the shelf.")


@app.get("/stock/{sku}")
def read_stock(sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")],
               reserve: Annotated[int, Query(ge=0)] = 0) -> StockOut:
    """Units available after the reserve."""
    return StockOut(sku=sku, quantity=max(120 - reserve, 0))


@app.get("/explained", include_in_schema=False)
def explain():
    document = app.openapi()
    operation = document["paths"]["/stock/{sku}"]["get"]
    return {
        "openapi": document["openapi"],
        "paths": list(document["paths"]),
        "operationId": operation["operationId"],
        "description": operation["description"],
        "parameters": operation["parameters"],
        "responses": list(operation["responses"]),
        "response_model": operation["responses"]["200"]["content"]["application/json"]["schema"],
        "StockOut": document["components"]["schemas"]["StockOut"],
    }
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn generation:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl "http://127.0.0.1:8000/stock/CBL-001?reserve=20"
curl http://127.0.0.1:8000/explained
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","quantity":100}

200 application/json
{"openapi":"3.1.0","paths":["/stock/{sku}"],"operationId":"read_stock_stock__sku__get","description":"Units available after the reserve.","parameters":[{"name":"sku","in":"path","required":true,"schema":{"type":"string","pattern":"^[A-Z]{3}-[0-9]{3}$","title":"Sku"}},{"name":"reserve","in":"query","required":false,"schema":{"type":"integer","minimum":0,"default":0,"title":"Reserve"}}],"responses":["200","422"],"response_model":{"$ref":"#/components/schemas/StockOut"},"StockOut":{"properties":{"sku":{"type":"string","title":"Sku"},"quantity":{"type":"integer","minimum":0.0,"title":"Quantity","description":"Units on the shelf."}},"type":"object","required":["sku","quantity"],"title":"StockOut"}}
```

El patrón del SKU, el mínimo y el valor por defecto de `reserve` están en el documento sin ningún texto extra. La respuesta 422 se añadió automáticamente, porque hay parámetros que validar. `/explained` no aparece en `paths`, porque usa `include_in_schema=False`.

## Errores comunes

Escribir el documento a mano junto al código: los dos acaban siendo distintos. Una ruta sin tipo de retorno: la respuesta aparece sin formato. Devolver un diccionario donde hay un modelo: el documento no sabe nada de él.

## Seguridad

El documento muestra todas las rutas, también las que la gente no debería conocer. `include_in_schema=False` solo oculta la ruta del documento: sigue abierta, y solo la autenticación la protege.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Abre http://127.0.0.1:8000/openapi.json en el navegador, con la aplicación start. Encuentra, para GET /products/{sku}, el origen de cada parte en el código. Después escribe lo que un cliente no puede descubrir leyéndolo.

## Resumen

El código es la fuente: tipos, límites y modelos se convierten en el documento.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Documentar operaciones](../documenting-operations/README.es.md)
