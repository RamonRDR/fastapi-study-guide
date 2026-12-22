# Filtrar la salida con response_model

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar response_model y anotaciones de tipo de retorno para filtrar y documentar respuestas

## Prerrequisitos

[Modelos separados de entrada y salida](../input-output-models/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

`response_model` en el decorador dice cómo es la respuesta. FastAPI valida lo que devolvió la función, conserva solo los campos declarados y usa el modelo en la documentación.

Si la función ya devuelve una instancia de ese modelo, la anotación de retorno, como `-> ProductRead`, hace el mismo trabajo. Usa `response_model` cuando la función devuelve otra cosa, como un diccionario o un objeto de la base de datos.

`response_model_exclude_none` elimina los campos con null. La respuesta es más pequeña, pero el cliente debe tratar con campos que a veces no existen.

## Ejemplos

La misma fila, devuelta en crudo, filtrada, sin nulls y con el contrato roto:

El ejemplo es el archivo `inventory-service/steps/m02/examples/response_model.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Response model")
row = {"sku": "CBL-001", "name": "USB-C cable 1 m", "price_cents": 1290, "supplier_cost_cents": 700}


class ProductRead(BaseModel):
    sku: str
    name: str
    price_cents: int
    discount: int | None = None


@app.get("/raw")
def read_raw():
    return row


@app.get("/filtered", response_model=ProductRead)
def read_filtered():
    return row


@app.get("/compact", response_model=ProductRead, response_model_exclude_none=True)
def read_compact():
    return row


@app.get("/broken", response_model=ProductRead)
def read_broken():
    return {"sku": "CBL-001"}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn response_model:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/raw
curl http://127.0.0.1:8000/filtered
curl http://127.0.0.1:8000/compact
curl -i http://127.0.0.1:8000/broken
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"supplier_cost_cents":700}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290,"discount":null}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290}

500 text/plain
Internal Server Error
```

La ruta en crudo filtró al exterior el costo del proveedor; la que tiene modelo no, y añadió `discount` con null. La última ruta devolvió datos incompletos, así que FastAPI se negó a enviarlos y respondió 500: el error es del servidor, no del cliente.

## Errores comunes

Devolver un diccionario con la anotación de un modelo: el editor se queja, así que prefiere `response_model`. Ver 500 en una ruta que parece correcta en el código: lee la terminal del servidor, que muestra un ResponseValidationError. Esperar que `response_model` proteja los logs: solo filtra la respuesta HTTP.

## Seguridad

Declara la salida en toda ruta que devuelve datos guardados. Si no, una nueva columna interna aparece en la API el día en que se crea.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Pon `response_model=list[ProductRead]` en GET /products y `response_model=ProductRead` en GET /products/{sku} y en POST /products. Confirma que el costo del proveedor desapareció de las tres.

## Resumen

El modelo de respuesta es un contrato: filtra, valida y documenta lo que sale del servidor.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Modelos separados de entrada y salida](../input-output-models/README.es.md) · [Siguiente: Leer errores de validación (422)](../validation-errors/README.es.md)
