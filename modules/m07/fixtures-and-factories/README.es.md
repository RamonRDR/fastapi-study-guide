# Fixtures, factories y datos ficticios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir fixtures y factories reutilizables que crean datos ficticios

## Prerrequisitos

[Probar autenticación y autorización](../testing-auth/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una fixture prepara algo que las pruebas necesitan. Una prueba la pide escribiendo su nombre como parámetro, y pytest la crea. Lo que viene después de `yield` se ejecuta al final y limpia. Una fixture puede pedir otra.

Por defecto, cada prueba recibe una nueva. `scope="module"` crea una sola para el archivo, lo que es bueno para algo costoso que no cambia.

Una factory es una función que crea datos válidos, y la prueba cambia solo lo que le importa. Así la prueba dice de qué trata, y un campo obligatorio nuevo se corrige en un solo lugar.

## Ejemplos

Las factories `make_item` y `make_order` crean pedidos ficticios:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_orders.py`:

```python
from itertools import count

import pytest
from fastapi.testclient import TestClient
from orders_app import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client


@pytest.fixture
def make_item():
    numbers = count(1)

    def make(**changes):
        return {"sku": f"TST-{next(numbers):03}", "quantity": 1, "unit_price_cents": 1000} | changes

    return make


@pytest.fixture
def make_order(make_item):
    def make(**changes):
        return {"customer": "Fictional Store", "items": [make_item()]} | changes

    return make


def test_total(client, make_order, make_item):
    order = make_order(items=[make_item(quantity=3), make_item(unit_price_cents=250)])
    assert client.post("/order-totals", json=order).json() == {"total_cents": 3250}


def test_items_have_different_skus(make_item):
    assert [make_item()["sku"], make_item()["sku"]] == ["TST-001", "TST-002"]


@pytest.mark.parametrize("changes", [{"customer": ""}, {"items": []}])
def test_invalid_order(client, make_order, changes):
    assert client.post("/order-totals", json=make_order(**changes)).status_code == 422
```

`inventory-service/steps/m07/examples/orders_app.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Orders")


class Item(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    quantity: int = Field(ge=1)
    unit_price_cents: int = Field(ge=0)


class Order(BaseModel):
    customer: str = Field(min_length=1)
    items: list[Item] = Field(min_length=1)


@app.post("/order-totals")
def total(order: Order):
    return {"total_cents": sum(item.quantity * item.unit_price_cents for item in order.items)}
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_orders.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

En la primera prueba aparecen solo la cantidad y el precio de 250, porque son los que explican el total: 3 × 1000 + 250. La numeración empieza de nuevo en cada prueba, así que los SKUs son siempre los mismos.

## Errores comunes

Una fixture que crea diez objetos para todas las pruebas: nadie sabe cuál importa. Valores aleatorios sin necesidad: un fallo no puede repetirse; usa un contador. Datos copiados de producción: llevan información personal; invéntalos.

## Seguridad

Una fixture con un alcance mayor se comparte, así que una prueba que la cambia afecta a las siguientes. Úsala solo para cosas que no cambian.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Mueve `engine`, `client` y `bearer` a un archivo `conftest.py` en la carpeta start: pytest los entrega a todos los archivos, sin import. Añade una factory `make_product` que guarda un producto en la base de prueba y úsala para acortar tus pruebas.

## Resumen

Las fixtures preparan y limpian; las factories crean datos válidos y muestran solo lo que importa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar autenticación y autorización](../testing-auth/README.es.md) · [Siguiente: Pruebas de contrato y de regresión](../contract-regression-tests/README.es.md)
