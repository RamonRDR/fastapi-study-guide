# Separar rutas, servicios y repositorios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Sacar las reglas de negocio de las path operations y llevarlas a servicios testeables

## Prerrequisitos

[Lifespan: arranque y cierre](../lifespan/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una ruta que lee la solicitud, aplica reglas, escribe datos y construye la respuesta es difícil de probar y de reutilizar. La división habitual tiene tres partes.

La ruta traduce HTTP: recibe datos y elige el estado. El servicio tiene las reglas de negocio y no sabe que HTTP existe. El repositorio guarda y lee, sin reglas.

Las partes se comunican con Python común. El servicio lanza sus propias excepciones, como `NotEnoughStock`, y la ruta decide que esa significa 409.

## Ejemplos

Retirar unidades del inventario, con la regla en el servicio:

El ejemplo es el archivo `inventory-service/steps/m03/examples/service_layer.py`:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query

app = FastAPI(title="Service layer")


class StockRepository:
    """Only stores and reads. No rules here."""

    def __init__(self):
        self.rows = {"CBL-001": 5}

    def get(self, sku: str) -> int | None:
        return self.rows.get(sku)

    def save(self, sku: str, quantity: int) -> None:
        self.rows[sku] = quantity


class NotEnoughStock(Exception):
    pass


class StockService:
    """Business rules. Knows nothing about HTTP."""

    def __init__(self, repository: StockRepository):
        self.repository = repository

    def take(self, sku: str, quantity: int) -> int:
        if quantity < 1:
            raise ValueError("The quantity must be positive.")
        current = self.repository.get(sku) or 0
        if quantity > current:
            raise NotEnoughStock(f"Only {current} left.")
        self.repository.save(sku, current - quantity)
        return current - quantity


repository = StockRepository()


def get_service() -> StockService:
    return StockService(repository)


@app.post("/stock/{sku}/take")
def take_stock(
    sku: str,
    quantity: Annotated[int, Query(ge=1)],
    service: Annotated[StockService, Depends(get_service)],
):
    try:
        return {"sku": sku, "left": service.take(sku, quantity)}
    except NotEnoughStock as error:
        raise HTTPException(409, str(error)) from error
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn service_layer:app --app-dir inventory-service/steps/m03/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=3"
curl -i -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=3"
curl -i -X POST "http://127.0.0.1:8000/stock/CBL-001/take?quantity=-3"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"sku":"CBL-001","left":2}

409 application/json
{"detail":"Only 2 left."}

422 application/json
{"detail":[{"type":"greater_than_equal","loc":["query","quantity"],"msg":"Input should be greater than or equal to 1","input":"-3","ctx":{"ge":1}}]}
```

La cantidad negativa se detiene en la ruta, con 422, y el servicio la comprueba de nuevo, porque quien lo llama puede no ser una ruta. La regla que impide un inventario negativo puede probarse creando un `StockService` con un repositorio, sin ningún servidor. El mismo servicio podría usarlo un comando o una tarea programada.

## Errores comunes

Lanzar HTTPException en el servicio: queda atado a la web. Un repositorio que decide quién puede comprar: las reglas se dispersan. Tres capas para una aplicación con dos rutas simples: la división tiene un costo, así que hazla cuando haya reglas que proteger.

## Seguridad

Pon en el servicio, y no solo en la ruta, las reglas que protegen datos. Otra ruta o tarea que use el mismo servicio obtiene la misma protección.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m03/start/inventory`, que creaste en la actividad de la lección sobre routers. Ejecuta la aplicación con este comando y reiníciala después de cada cambio:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/start --host 127.0.0.1 --port 8000
```

Termina la división de tu proyecto: mueve las reglas de producto no encontrado y de SKU repetido a un `ProductService` y deja que las rutas traduzcan sus excepciones a 404 y 409. La solución de referencia queda así:

```text
solution/inventory/
  main.py          application, lifespan and routers
  products.py      routes of /products
  dependencies.py  what the routes ask for
  service.py       rules
  repository.py    data
  models.py        Pydantic models
  settings.py      environment variables
```

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn inventory.main:app --app-dir inventory-service/steps/m03/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl "http://127.0.0.1:8000/products?limit=1&offset=1"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m03/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m03/requests/new-product.json"
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

Las respuestas, en orden:

```text
200 application/json
[{"sku":"LMP-001","name":"Desk lamp","quantity":15}]

201 application/json
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":40}

409 application/json
{"detail":"This SKU already exists."}

404 application/json
{"detail":"Product not found."}
```

## Resumen

Las rutas hablan HTTP, los servicios guardan las reglas y los repositorios guardan los datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Lifespan: arranque y cierre](../lifespan/README.es.md)
