# Leer errores de validación (422)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer la estructura de un error 422 y relacionar cada error con la entrada que lo causó

## Prerrequisitos

[Filtrar la salida con response_model](../response-model/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

El estado 422 significa que el servidor entendió la solicitud, pero los datos rompen una regla. Por defecto, el cuerpo tiene una lista llamada `detail`, con un objeto por problema.

En cada objeto, `type` es un código estable para programas, `loc` es el camino hasta el valor, `msg` es un texto para personas e `input` es lo que se recibió. Cuando hay un límite implicado, está en `ctx`.

Lee `loc` de izquierda a derecha: primero el origen, que es path, query, header, cookie o body; después los nombres de los campos; y, dentro de listas, la posición.

## Ejemplos

Una solicitud con errores en el path, en la query y en el cuerpo:

El ejemplo es el archivo `inventory-service/steps/m02/examples/validation_errors.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Validation errors")


class Item(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    customer: str
    items: list[Item]


@app.post("/stores/{store_id}/orders")
def create_order(store_id: int, order: Order, urgent: bool = False):
    return {"accepted": True}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/store-order-bad.json`:

```json
{
  "items": [
    {
      "sku": "CBL-001",
      "quantity": "two"
    },
    {
      "sku": "LMP-001",
      "quantity": 0
    }
  ]
}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn validation_errors:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/stores/north/orders?urgent=maybe -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/store-order-bad.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
422 application/json
{"detail":[{"type":"int_parsing","loc":["path","store_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"north"},{"type":"bool_parsing","loc":["query","urgent"],"msg":"Input should be a valid boolean, unable to interpret input","input":"maybe"},{"type":"missing","loc":["body","customer"],"msg":"Field required","input":{"items":[{"sku":"CBL-001","quantity":"two"},{"sku":"LMP-001","quantity":0}]}},{"type":"int_parsing","loc":["body","items",0,"quantity"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"two"},{"type":"greater_than","loc":["body","items",1,"quantity"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}}]}
```

Hay cinco problemas de tres orígenes en la misma respuesta: la tienda, el parámetro `urgent`, el cliente ausente y una cantidad en cada artículo. La función no se ejecutó.

## Errores comunes

Mostrar `msg` directamente al usuario final: el texto está en inglés y puede cambiar entre versiones, así que traduce a partir de `type`. Mirar solo el primer elemento de la lista: puede haber otros. Usar 400 en una ruta y 422 en otra para el mismo tipo de error: elige un significado para cada uno y mantenlo en toda la API.

## Seguridad

`input` repite lo que envió el cliente. Si un campo puede contener una contraseña, esta respuesta y tus logs la mostrarían; el módulo sobre errores enseña a controlar el formato.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Envía a POST /products un cuerpo con tres errores en campos distintos. Para cada error, anota `type` y `loc` y busca en tu código la regla que lo produjo.

## Resumen

En un 422, `loc` dice dónde, `type` dice qué regla y `msg` lo explica.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtrar la salida con response_model](../response-model/README.es.md) · [Siguiente: Serialización, alias y modo JSON](../serialization/README.es.md)
