# Actualizaciones parciales con PATCH

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar actualizaciones parciales con exclude_unset sin sobrescribir campos ausentes

## Prerrequisitos

[Serialización, alias y modo JSON](../serialization/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

En un PATCH, un campo ausente significa no lo toques, y un campo con null significa bórralo. El modelo debe distinguir los dos.

Pydantic recuerda qué campos envió el cliente. `model_dump(exclude_unset=True)` devuelve solo esos, aunque un valor enviado sea igual al valor por defecto.

En el modelo de PATCH todos los campos tienen un valor por defecto, así que ninguno es obligatorio. Esos valores nunca se usan: `exclude_unset` los deja fuera. Un campo que no puede ser null, como el precio, conserva su tipo sin None, así que un null explícito recibe 422.

## Ejemplos

El producto primero cambia de precio y después borra su nota:

El ejemplo es el archivo `inventory-service/steps/m02/examples/partial_updates.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Partial updates")


class Product(BaseModel):
    name: str
    price_cents: int = Field(gt=0)
    note: str | None = None


class ProductPatch(BaseModel):
    name: str = "unused"
    price_cents: int = Field(default=1, gt=0)
    note: str | None = None


stored = {"value": Product(name="USB-C cable 1 m", price_cents=1290, note="Blue box")}


@app.get("/product")
def read_product() -> Product:
    return stored["value"]


@app.patch("/product")
def update_product(patch: ProductPatch) -> Product:
    changes = patch.model_dump(exclude_unset=True)
    stored["value"] = stored["value"].model_copy(update=changes)
    return stored["value"]
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/patch-price.json`:

```json
{
  "price_cents": 1190
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/patch-note.json`:

```json
{
  "note": null
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/practice-create.json`:

```json
{
  "sku": "CBL-002",
  "name": "  HDMI   cable 2 m ",
  "category": "cables",
  "priceCents": 2490,
  "quantity": 40,
  "dimensions": {
    "widthMm": 90,
    "heightMm": 180
  }
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/practice-patch.json`:

```json
{
  "priceCents": 1190
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/empty.json`:

```json
{}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/blank-name.json`:

```json
{
  "name": "   "
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn partial_updates:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X PATCH http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/patch-price.json"
curl -X PATCH http://127.0.0.1:8000/product -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/patch-note.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"name":"USB-C cable 1 m","price_cents":1190,"note":"Blue box"}

200 application/json
{"name":"USB-C cable 1 m","price_cents":1190,"note":null}
```

El primer PATCH cambió solo el precio y conservó la nota. El segundo envió null para la nota, y solo ella se borró.

## Errores comunes

Usar `model_dump()` sin `exclude_unset`: todo campo no enviado vuelve al valor por defecto. Usar `exclude_none` en su lugar: el cliente ya no puede borrar nada. Confiar en que `model_copy(update=...)` valida: no lo hace, así que el modelo de PATCH debe llevar las reglas.

## Seguridad

Dos clientes que cambian el mismo producto al mismo tiempo pueden deshacer el trabajo del otro. El módulo sobre errores y respuestas muestra ETag, una forma de detectarlo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Crea `ProductPatch`, con nombre, precio y cantidad, y añade PATCH /products/{sku}. Con un `model_validator`, rechaza un cuerpo vacío comprobando `model_fields_set`. Aplica aquí también la regla del nombre: pon la limpieza en una función y llámala desde los validadores de los dos modelos, para que un PATCH no guarde lo que un POST rechaza. Los archivos practice-create, practice-patch, empty y blank-name, en la carpeta requests, sirven de prueba.

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl http://127.0.0.1:8000/products
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/practice-create.json"
curl -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/practice-patch.json"
curl -i -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/empty.json"
curl -i -X PATCH http://127.0.0.1:8000/products/CBL-001 -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/blank-name.json"
```

Las respuestas, en orden:

```text
200 application/json
[{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120,"dimensions":null}]

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","category":"cables","priceCents":2490,"quantity":40,"dimensions":{"widthMm":90,"heightMm":180}}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1190,"quantity":120,"dimensions":null}

422 application/json
{"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, send at least one field","input":{},"ctx":{"error":{}}}]}

422 application/json
{"detail":[{"type":"value_error","loc":["body","name"],"msg":"Value error, the name must not be blank","input":"   ","ctx":{"error":{}}}]}
```

## Resumen

El modelo de PATCH no tiene campos obligatorios, y `exclude_unset=True` aplica solo lo que envió el cliente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Serialización, alias y modo JSON](../serialization/README.es.md)
