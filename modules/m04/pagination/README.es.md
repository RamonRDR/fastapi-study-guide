# Paginación, filtros y ordenación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Implementar paginación con limit y offset, filtros, ordenación y conteo total

## Prerrequisitos

[Headers de respuesta y Location](../response-headers/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una lista que crece necesita páginas. Con `limit` y `offset`, el cliente dice cuántos elementos quiere y cuántos saltar. La respuesta trae los elementos y también el `total`, para que el cliente sepa si hay más.

Los filtros van antes del conteo: `total` es el número de elementos que pasaron el filtro, no el tamaño de la tabla.

La paginación solo funciona con un orden fijo. Cuando dos elementos empatan, decide un segundo criterio que nunca se repite, como el SKU. Un `Literal` limita las opciones de orden a las que ofreces.

## Ejemplos

Los productos se filtran, se ordenan, se cuentan y se cortan, en ese orden:

El ejemplo es el archivo `inventory-service/steps/m04/examples/pagination.py`:

```python
from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Pagination")


class Product(BaseModel):
    sku: str
    category: str
    price_cents: int


class ProductPage(BaseModel):
    items: list[Product]
    total: int
    limit: int
    offset: int


products = [
    Product(sku="CBL-001", category="cables", price_cents=1290),
    Product(sku="CBL-002", category="cables", price_cents=2490),
    Product(sku="CBL-003", category="cables", price_cents=1290),
    Product(sku="LMP-001", category="lighting", price_cents=8990),
]


@app.get("/products")
def list_products(
    category: str | None = None,
    sort: Literal["sku", "price_cents", "-price_cents"] = "sku",
    limit: Annotated[int, Query(ge=1, le=50)] = 2,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ProductPage:
    found = [p for p in products if category is None or p.category == category]
    found.sort(key=lambda p: p.sku)
    if sort != "sku":
        found.sort(key=lambda p: p.price_cents, reverse=sort.startswith("-"))
    return ProductPage(items=found[offset:offset + limit], total=len(found), limit=limit, offset=offset)
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn pagination:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/products?offset=2"
curl "http://127.0.0.1:8000/products?category=cables&sort=-price_cents&limit=3"
curl "http://127.0.0.1:8000/products?offset=100"
curl -i "http://127.0.0.1:8000/products?sort=name"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"items":[{"sku":"CBL-001","category":"cables","price_cents":1290},{"sku":"CBL-002","category":"cables","price_cents":2490}],"total":4,"limit":2,"offset":0}

200 application/json
{"items":[{"sku":"CBL-003","category":"cables","price_cents":1290},{"sku":"LMP-001","category":"lighting","price_cents":8990}],"total":4,"limit":2,"offset":2}

200 application/json
{"items":[{"sku":"CBL-002","category":"cables","price_cents":2490},{"sku":"CBL-001","category":"cables","price_cents":1290},{"sku":"CBL-003","category":"cables","price_cents":1290}],"total":3,"limit":3,"offset":0}

200 application/json
{"items":[],"total":4,"limit":2,"offset":100}

422 application/json
{"detail":[{"type":"literal_error","loc":["query","sort"],"msg":"Input should be 'sku', 'price_cents' or '-price_cents'","input":"name","ctx":{"expected":"'sku', 'price_cents' or '-price_cents'"}}]}
```

La segunda página continúa donde terminó la primera. En el orden por precio, los dos productos de 1290 quedan en el orden del SKU. Un offset más allá del final da una lista vacía con 200, porque la solicitud es válida.

## Errores comunes

Contar después de cortar: `total` se convierte en el tamaño de la página. Sin un orden fijo: el mismo elemento aparece en dos páginas y otro en ninguna. Un offset muy grande en una base de datos: lee y descarta todo lo anterior; para listas largas, un cursor basado en el último elemento es más rápido.

## Seguridad

Define siempre un máximo para `limit`. Nunca pases el texto de orden directamente a una consulta de la base de datos: la lista cerrada de opciones es lo que te protege.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m04/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Haz que GET /products devuelva `ProductPage`, con items, total, limit y offset. Acepta `sort` con las opciones `sku` y `-quantity` y usa el SKU para desempatar.

## Resumen

Filtra, ordena con un criterio de desempate, cuenta y solo entonces corta la página.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Headers de respuesta y Location](../response-headers/README.es.md) · [Siguiente: Respuestas vacías y condicionales](../conditional-responses/README.es.md)
