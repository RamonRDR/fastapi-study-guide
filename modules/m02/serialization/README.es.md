# Serialización, alias y modo JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Controlar la serialización con alias, model_dump y el modo JSON

## Prerrequisitos

[Leer errores de validación (422)](../validation-errors/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Serializar es convertir el objeto en algo que puede viajar. `model_dump()` conserva tipos de Python, como `Decimal` y `date`; `model_dump(mode="json")` devuelve solo lo que existe en JSON.

Un alias es el nombre público de un campo. Con `alias_generator=to_camel`, el código usa `weight_kg` y el JSON usa `weightKg`. `populate_by_name=True` permite que tu propio código cree el objeto con el nombre de Python.

FastAPI responde con los alias por defecto. Cuando llamas tú a `model_dump`, los alias aparecen solo con `by_alias=True`.

## Ejemplos

El mismo objeto como respuesta, como diccionarios y como entrada:

El ejemplo es el archivo `inventory-service/steps/m02/examples/serialization.py`:

```python
from datetime import date
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

app = FastAPI(title="Serialization")


class Product(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    sku: str
    weight_kg: Decimal
    available_from: date


product = Product(sku="CBL-001", weight_kg=Decimal("0.050"), available_from=date(2026, 1, 15))


@app.get("/product")
def read_product() -> Product:
    return product


@app.get("/dumps")
def show_dumps():
    return {
        "python": str(product.model_dump()),
        "json": product.model_dump(mode="json"),
        "byAlias": product.model_dump(mode="json", by_alias=True, exclude={"sku"}),
    }


@app.post("/product")
def receive_product(received: Product) -> Product:
    return received
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/camel.json`:

```json
{
  "sku": "CBL-002",
  "weightKg": "0.120",
  "availableFrom": "2026-02-01"
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn serialization:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/product
curl http://127.0.0.1:8000/dumps
curl -X POST http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/camel.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","weightKg":"0.050","availableFrom":"2026-01-15"}

200 application/json
{"python":"{'sku': 'CBL-001', 'weight_kg': Decimal('0.050'), 'available_from': datetime.date(2026, 1, 15)}","json":{"sku":"CBL-001","weight_kg":"0.050","available_from":"2026-01-15"},"byAlias":{"weightKg":"0.050","availableFrom":"2026-01-15"}}

200 application/json
{"sku":"CBL-002","weightKg":"0.120","availableFrom":"2026-02-01"}
```

En el texto `python` se ven `Decimal` y `datetime.date`; en el `json`, solo textos. La entrada llegó con los nombres públicos y la respuesta los conservó.

## Errores comunes

Pasar un `model_dump()` con fechas a `json.dumps`: falla, así que usa el modo JSON. Mezclar dos estilos de nombres en la misma API: elige uno y aplícalo con una clase base. Cambiar un alias en una API publicada: para el cliente, el campo desapareció.

## Seguridad

`exclude` en el dump es útil, pero fácil de olvidar en una de las llamadas. Para campos que nunca deben salir, usa un modelo de salida sin ellos.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Crea `ApiModel`, con `alias_generator=to_camel`, `populate_by_name=True` y `extra="forbid"`, y haz que tus modelos hereden de él. En `ProductRead`, usa `extra="ignore"`, porque las filas guardadas tienen campos internos. Comprueba que las respuestas ahora usan `priceCents`.

## Resumen

Nombres de Python por dentro, nombres públicos por fuera: los alias traducen, y el modo JSON hace que los valores puedan viajar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Leer errores de validación (422)](../validation-errors/README.es.md) · [Siguiente: Actualizaciones parciales con PATCH](../partial-updates/README.es.md)
