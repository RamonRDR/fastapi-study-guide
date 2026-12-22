# Recibir un cuerpo de solicitud

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aceptar un cuerpo de solicitud JSON y combinarlo con parámetros de path y de query

## Prerrequisitos

[Validar parámetros con Path y Query](../parameter-validation/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

GET envía sus datos en la URL; para crear o reemplazar algo, el cliente envía un cuerpo JSON. Describes ese cuerpo con una clase que hereda de `BaseModel`, de Pydantic.

FastAPI mira cada argumento: si el nombre está en el path, es un parámetro de path; si el tipo es un modelo, es el cuerpo; si es un tipo simple, es un parámetro de query. Los tres pueden aparecer en la misma función.

Dentro de la función recibes un objeto, no un diccionario: usa `entry.quantity`. El próximo módulo profundiza en los modelos.

## Ejemplos

La ruta combina el número del almacén en el path, un parámetro de query opcional y un cuerpo JSON.

El ejemplo es el archivo `inventory-service/steps/m01/examples/request_body_basics.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Request body")


class StockEntry(BaseModel):
    sku: str
    quantity: int
    note: str | None = None


@app.post("/warehouses/{warehouse_id}/entries")
def add_entry(warehouse_id: int, entry: StockEntry, dry_run: bool = False):
    return {"warehouseId": warehouse_id, "dryRun": dry_run, "entry": entry, "boxes": entry.quantity // 10}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m01/requests/entry.json`:

```json
{
  "sku": "CBL-001",
  "quantity": 25
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m01/requests/entry-invalid.json`:

```json
{
  "sku": "CBL-001",
  "quantity": "many"
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn request_body_basics:app --app-dir inventory-service/steps/m01/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST "http://127.0.0.1:8000/warehouses/3/entries?dry_run=true" -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/entry.json"
curl -i -X POST http://127.0.0.1:8000/warehouses/3/entries -H "Content-Type: application/json" -d "@inventory-service/steps/m01/requests/entry-invalid.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"warehouseId":3,"dryRun":true,"entry":{"sku":"CBL-001","quantity":25,"note":null},"boxes":2}

422 application/json
{"detail":[{"type":"int_parsing","loc":["body","quantity"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"many"}]}
```

El modelo rellenó `note` con null, porque el campo tiene valor por defecto. El segundo cuerpo tiene texto donde se exige un número, así que la respuesta es 422 y `loc` empieza por body.

## Errores comunes

Olvidar el header Content-Type: curl envía el cuerpo como datos de formulario y FastAPI responde 422. curl no encuentra el archivo: ejecuta el comando en la carpeta del repositorio. JSON con comillas simples o una coma después del último campo: no es un JSON válido.

## Seguridad

El modelo comprueba tipos, no intenciones: una cantidad de menos 500 sigue siendo un entero. Trata todo lo que llega en el cuerpo como dato no confiable hasta tener reglas para ello.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m01/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m01/start --host 127.0.0.1 --port 8000
```

Crea dos modelos: `ProductData`, con name, category, priceCents y quantity (por defecto 0), y `NewProduct`, que hereda de él y añade sku. Da al sku el mismo formato que en el path, con `sku: str = Field(pattern=...)` y `Field` importado de `pydantic`; si no, podrías crear un producto que ninguna otra ruta acepta. Después añade POST /products, que recibe un `NewProduct`, guarda `product.model_dump()` en el diccionario y lo devuelve.

Para probarlo, usa el archivo `inventory-service/steps/m01/requests/new-product.json` como cuerpo.

## Resumen

Declara el cuerpo como un modelo de Pydantic, y FastAPI lee el JSON, lo valida y entrega un objeto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Validar parámetros con Path y Query](../parameter-validation/README.es.md) · [Siguiente: Elegir códigos de estado](../status-codes/README.es.md)
