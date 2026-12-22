# Documentar operaciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Añadir resúmenes, descripciones, tags, ejemplos y respuestas de error documentadas

## Prerrequisitos

[Cómo FastAPI genera OpenAPI](../openapi-generation/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Los tipos dicen el formato. El texto dice el significado: qué hace la operación, en qué unidad está un valor, cuándo ocurre un error.

`summary` es un título corto, y la docstring es la descripción, con Markdown. `tags` agrupa las operaciones. `description` en `Path`, `Query` y `Field` explica cada valor, y `examples` muestra uno realista.

`responses` documenta las respuestas que FastAPI no puede adivinar, como un 404. Solo documenta: es el código el que debe devolver de verdad esa respuesta con ese formato.

## Ejemplos

La ruta de producto está documentada, y `/documented` muestra una parte del resultado:

El ejemplo es el archivo `inventory-service/steps/m09/examples/documenting.py`:

```python
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="Documenting operations", openapi_tags=[{"name": "products", "description": "The catalog."}])


class ProductOut(BaseModel):
    model_config = ConfigDict(json_schema_extra={"examples": [{"sku": "CBL-001", "name": "USB-C cable 1 m"}]})
    sku: str = Field(description="Three letters, a hyphen and three digits.")
    name: str


class ErrorOut(BaseModel):
    detail: str


Sku = Annotated[str, Path(description="The product code.", examples=["CBL-001"])]


@app.get("/products/{sku}", tags=["products"], summary="Read one product", response_description="The product.",
         responses={404: {"model": ErrorOut, "description": "There is no product with this SKU."}})
def read_product(sku: Sku) -> ProductOut:
    """Read the public data of a product.

    The supplier cost is **not** part of the answer.
    """
    if sku != "CBL-001":
        raise HTTPException(404, "Product not found.")
    return ProductOut(sku=sku, name="USB-C cable 1 m")


@app.get("/documented", include_in_schema=False)
def documented():
    operation = app.openapi()["paths"]["/products/{sku}"]["get"]
    return {"tags": operation["tags"], "summary": operation["summary"], "description": operation["description"],
            "responses": {status: answer["description"] for status, answer in operation["responses"].items()}}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn documenting:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/XXX-999
curl http://127.0.0.1:8000/documented
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m"}

404 application/json
{"detail":"Product not found."}

200 application/json
{"tags":["products"],"summary":"Read one product","description":"Read the public data of a product.\n\nThe supplier cost is **not** part of the answer.","responses":{"200":"The product.","404":"There is no product with this SKU.","422":"Validation Error"}}
```

El documento ahora tiene un título, una descripción, un grupo y el significado de cada estado. El 404 real tiene el formato de `ErrorOut`, que era el prometido.

## Errores comunes

Repetir el nombre de la función como texto: no añade nada. Documentar un 404 que el código nunca devuelve, o lo contrario: prueba los dos juntos. Un ejemplo que no pasa la validación: copia uno que funciona.

## Seguridad

Las descripciones y los ejemplos son públicos: no escribas nombres internos, datos reales, claves ni problemas aún no corregidos. Una docstring aparece en el documento; los comentarios con `#` no.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

En `main.py`, da a cada ruta un summary y una tag, describe el SKU con un ejemplo y documenta el 404 con un modelo. Abre `/docs` y léelo como si vieras la API por primera vez.

## Resumen

Documenta el significado, las unidades y los errores, y cumple la promesa en el código.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cómo FastAPI genera OpenAPI](../openapi-generation/README.es.md) · [Siguiente: Personalizar el documento OpenAPI](../customizing-openapi/README.es.md)
