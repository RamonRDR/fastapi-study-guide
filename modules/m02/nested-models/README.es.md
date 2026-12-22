# Modelos anidados y colecciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar objetos anidados, listas y diccionarios en cuerpos de solicitud

## Prerrequisitos

[Tipos de campo y restricciones](../field-types-and-constraints/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un campo puede ser otro modelo. El JSON pasa a tener un objeto dentro de otro, y cada nivel lo valida su propia clase.

`list[OrderItem]` es una lista en la que cada elemento sigue el modelo. `dict[str, str]` es un objeto de claves libres, útil para etiquetas, pero documenta poco: prefiere un modelo cuando conoces los nombres.

La ubicación del error sigue el camino hasta el problema. Las listas aparecen con la posición, empezando por cero.

## Ejemplos

Un pedido con dirección, lista de artículos y etiquetas libres:

El ejemplo es el archivo `inventory-service/steps/m02/examples/nested_models.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Nested models")


class Address(BaseModel):
    city: str
    street: str


class OrderItem(BaseModel):
    sku: str
    quantity: int = Field(gt=0)


class Order(BaseModel):
    deliver_to: Address
    items: list[OrderItem] = Field(min_length=1)
    labels: dict[str, str] = {}


@app.post("/orders")
def create_order(order: Order):
    units = sum(item.quantity for item in order.items)
    return {"city": order.deliver_to.city, "units": units, "labels": order.labels}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/order.json`:

```json
{
  "deliver_to": {
    "city": "Recife",
    "street": "Rua das Flores, 10"
  },
  "items": [
    {
      "sku": "CBL-001",
      "quantity": 2
    },
    {
      "sku": "LMP-001",
      "quantity": 1
    }
  ],
  "labels": {
    "channel": "store"
  }
}
```

El cuerpo de la solicitud está en el archivo `inventory-service/steps/m02/requests/order-bad.json`:

```json
{
  "deliver_to": {
    "city": "Recife"
  },
  "items": [
    {
      "sku": "CBL-001",
      "quantity": 2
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
python -m uvicorn nested_models:app --app-dir inventory-service/steps/m02/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/order.json"
curl -i -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d "@inventory-service/steps/m02/requests/order-bad.json"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"city":"Recife","units":3,"labels":{"channel":"store"}}

422 application/json
{"detail":[{"type":"missing","loc":["body","deliver_to","street"],"msg":"Field required","input":{"city":"Recife"}},{"type":"greater_than","loc":["body","items",1,"quantity"],"msg":"Input should be greater than 0","input":0,"ctx":{"gt":0}}]}
```

En el código, los artículos son objetos, así que `item.quantity` funciona. En la segunda respuesta, un error está en la calle de la dirección y el otro en el artículo de la posición 1, el segundo de la lista.

## Errores comunes

Aceptar una lista vacía sin darse cuenta: usa `min_length=1` en la lista cuando necesita al menos un elemento. Buscar el primer artículo en la posición 1: las posiciones empiezan en cero. Modelos con muchos niveles: resultan difíciles de usar y de cambiar, así que mantenlos poco profundos.

## Seguridad

Limita también el tamaño de las listas, con `max_length`. Una solicitud con un millón de artículos cuesta memoria y tiempo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m02/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m02/start --host 127.0.0.1 --port 8000
```

Crea el modelo `Dimensions`, con `width_mm` y `height_mm`, ambos mayores que cero, y añade `dimensions: Dimensions | None = None` a `NewProduct`. Crea un producto con dimensiones y otro sin ellas.

## Resumen

Los modelos pueden contener modelos y listas de modelos, y `loc` muestra el camino hasta el valor inválido.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tipos de campo y restricciones](../field-types-and-constraints/README.es.md) · [Siguiente: Validadores de campo y de modelo](../validators/README.es.md)
