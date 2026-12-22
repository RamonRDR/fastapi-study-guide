# Validadores de campo y de modelo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir validadores de campo y de modelo para reglas que los tipos por sí solos no expresan

## Prerrequisitos

[Modelos anidados y colecciones](../nested-models/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Algunas reglas no caben en un tipo: limpiar un texto o comparar dos campos. Para ellas escribes validadores, que son métodos del modelo.

`field_validator` recibe el valor de un campo y debe devolver el valor que se guardará. Por defecto se ejecuta después de comprobar el tipo, así que el valor ya tiene el tipo correcto.

`model_validator(mode="after")` se ejecuta cuando todos los campos son válidos y puede compararlos. Devuelve `self`. En ambos casos, rechaza los datos con `ValueError`; Pydantic lo convierte en un error de validación.

## Ejemplos

Una promoción limpia su SKU y comprueba su período:

El ejemplo es el archivo `inventory-service/steps/m02/examples/validators.py`:

```python
from datetime import date

from fastapi import FastAPI
from pydantic import BaseModel, field_validator, model_validator

app = FastAPI(title="Validators")


class Promotion(BaseModel):
    sku: str
    starts: date
    ends: date

    @field_validator("sku")
    @classmethod
    def normalize_sku(cls, value: str) -> str:
        value = value.strip().upper()
        if "-" not in value:
            raise ValueError("the SKU needs a hyphen")
        return value

    @model_validator(mode="after")
    def check_period(self):
        if self.ends < self.starts:
            raise ValueError("ends must not be before starts")
        return self


@app.post("/promotions")
def create_promotion(promotion: Promotion):
    return promotion
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/promotion.json`:

```json
{
  "sku": " cbl-001 ",
  "starts": "2026-03-01",
  "ends": "2026-03-31"
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/promotion-bad.json`:

```json
{
  "sku": "CBL-001",
  "starts": "2026-03-31",
  "ends": "2026-03-01"
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn validators:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/promotions -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/promotion.json"
curl -i -X POST http://127.0.0.1:8000/promotions -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/promotion-bad.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","starts":"2026-03-01","ends":"2026-03-31"}

422 application/json
{"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, ends must not be before starts","input":{"sku":"CBL-001","starts":"2026-03-31","ends":"2026-03-01"},"ctx":{"error":{}}}]}
```

El SKU llegó con espacios y minúsculas y salió normalizado. En la segunda respuesta, `loc` es solo body, porque el error es del modelo completo y no de un campo.

## Errores comunes

Olvidar devolver el valor: el campo se convierte en None. Lanzar HTTPException dentro de un modelo: el modelo no debe conocer HTTP, así que lanza ValueError. Consultar una base de datos en un validador: deja ahí solo reglas que dependen de los propios datos.

## Seguridad

El mensaje de tu ValueError llega al cliente. Escribe qué está mal en los datos, sin detalles internos.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Añade a `NewProduct` un `field_validator` para el nombre que elimine los espacios sobrantes, con `" ".join(value.split())`, y rechace un nombre que quede en blanco. Pruébalo con un nombre hecho solo de espacios.

## Resumen

Un campo: `field_validator`. Varios campos juntos: `model_validator`. Para rechazar: `ValueError`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Modelos anidados y colecciones](../nested-models/README.es.md) · [Siguiente: Modelos separados de entrada y salida](../input-output-models/README.es.md)
