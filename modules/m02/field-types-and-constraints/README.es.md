# Tipos de campo y restricciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Restringir campos con Field, tipos anotados y tipos estándar

## Prerrequisitos

[Modelos de Pydantic v2](../pydantic-basics/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

`Field` añade reglas a un campo: `min_length` y `max_length` para textos, `gt`, `ge`, `lt` y `le` para números y `pattern` para un formato.

Muchas reglas ya son tipos. `date` acepta solo fechas reales, `Decimal` guarda números decimales exactos y `Literal` acepta solo los valores enumerados.

Cuando una regla se repite, dale un nombre con `Annotated`. En el ejemplo, `Sku` es un tipo que lleva su pattern y su descripción, y cualquier modelo puede usarlo.

## Ejemplos

Un producto con un tipo con nombre, textos limitados, una lista cerrada y un peso exacto:

El ejemplo es el archivo `inventory-service/steps/m02/examples/field_types_and_constraints.py`:

```python
from datetime import date
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Field types and constraints")

Sku = Annotated[str, Field(pattern=r"^[A-Z]{3}-[0-9]{3}$", description="Three letters, a hyphen and three digits.")]


class Product(BaseModel):
    sku: Sku
    name: str = Field(min_length=1, max_length=80)
    unit: Literal["piece", "box"] = "piece"
    price_cents: int = Field(gt=0)
    weight_kg: Decimal = Field(gt=0, max_digits=6, decimal_places=3)
    available_from: date


@app.post("/products")
def create_product(product: Product):
    return product
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/field-ok.json`:

```json
{
  "sku": "CBL-002",
  "name": "HDMI cable 2 m",
  "unit": "box",
  "price_cents": 2490,
  "weight_kg": "0.120",
  "available_from": "2026-02-01"
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/field-bad.json`:

```json
{
  "sku": "cable",
  "name": "",
  "unit": "bag",
  "price_cents": 0,
  "weight_kg": "0.12345",
  "available_from": "2026-02-30"
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn field_types_and_constraints:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/field-ok.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/field-bad.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","unit":"box","price_cents":2490,"weight_kg":"0.120","available_from":"2026-02-01"}

422 application/json
{"detail":[{"type":"string_pattern_mismatch","loc":["body","sku"],"msg":"String should match pattern '^[A-Z]{3}-[0-9]{3}$'","input":"cable","ctx":{"pattern":"^[A-Z]{3}-[0-9]{3}$"}},{"type":"string_too_short","loc":["body","name"],"msg":"String should have at least 1 character","input":"","ctx":{"min_length":1}},{"type":"literal_error","loc":["body","unit"],"msg":"Input should be 'piece' or 'box'","input":"bag","ctx":{"expected":"'piece' or 'box'"}},{"type":"greater_than","loc":["body","price_cents"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}},{"type":"decimal_max_places","loc":["body","weight_kg"],"msg":"Decimal input should have no more than 3 decimal places","input":"0.12345","ctx":{"decimal_places":3}},{"type":"date_from_datetime_parsing","loc":["body","available_from"],"msg":"Input should be a valid date or datetime, day value is outside expected range","input":"2026-02-30","ctx":{"error":"day value is outside expected range"}}]}
```

El segundo cuerpo tiene un problema en cada campo, y Pydantic informó de todos a la vez, así que el cliente puede corregirlo todo en un intento. El peso volvió como texto para conservar los tres decimales.

## Errores comunes

Usar `float` para dinero o medidas que necesitan dígitos exactos: usa enteros en céntimos o `Decimal`. Un `min_length=1` que deja pasar un nombre hecho solo de espacios: la longitud cuenta los espacios, y la lección sobre validadores muestra cómo limpiarlos. Poner la regla solo en el front-end: otros clientes no pasan por él.

## Seguridad

Da un tamaño máximo a los textos. Sin él, un cliente puede enviar megabytes en un campo que debería guardar un nombre.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

En `NewProduct`, aplica el pattern del SKU, limita el nombre a 80 caracteres, exige un precio mayor que cero y una cantidad mayor o igual a cero. Envía valores inválidos y lee cada mensaje.

## Resumen

Usa primero tipos precisos, `Field` para límites y `Annotated` para dar nombre a una regla repetida.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Modelos de Pydantic v2](../pydantic-basics/README.es.md) · [Siguiente: Modelos anidados y colecciones](../nested-models/README.es.md)
