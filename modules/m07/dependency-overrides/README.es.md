# Sobrescritura de dependencias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Sustituir dependencias en las pruebas con dependency_overrides

## Prerrequisitos

[Probar con TestClient](../test-client/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Algunas dependencias son malas para las pruebas: un servicio externo es lento y puede fallar, y la fecha cambia cada día. `app.dependency_overrides` es un diccionario que las sustituye solo en las pruebas. La clave es la función original, y el valor es otra función.

La aplicación no cambia. Esa es una ventaja de recibir las cosas con `Depends` en lugar de crearlas dentro de la ruta.

Un fake es un objeto pequeño con los mismos métodos. Puede dar una respuesta fija, fallar cuando se le pide y recordar las llamadas. Con él, pruebas el fallo del proveedor sin esperar un fallo real.

## Ejemplos

La aplicación de cotizaciones necesita un proveedor y la fecha de hoy. Las pruebas sustituyen ambos:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_quotes.py`:

```python
from datetime import date

import pytest
from fastapi.testclient import TestClient
from quotes_app import SupplierUnavailable, app, get_supplier, get_today


class FakeSupplier:
    def __init__(self, cost=None):
        self.cost = cost
        self.asked = []

    def cost_cents(self, sku):
        self.asked.append(sku)
        if self.cost is None:
            raise SupplierUnavailable
        return self.cost


@pytest.fixture
def client():
    app.dependency_overrides[get_today] = lambda: date(2030, 1, 31)
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


def test_quote_uses_the_supplier_cost(client):
    supplier = FakeSupplier(cost=610)
    app.dependency_overrides[get_supplier] = lambda: supplier
    assert client.get("/quotes/CBL-001").json() == {"sku": "CBL-001", "cost_cents": 610, "date": "2030-01-31"}
    assert supplier.asked == ["CBL-001"]


def test_supplier_failure_becomes_503(client):
    app.dependency_overrides[get_supplier] = lambda: FakeSupplier()
    response = client.get("/quotes/CBL-001")
    assert (response.status_code, response.json()) == (503, {"detail": "The supplier is not available."})


def test_overrides_were_removed():
    assert app.dependency_overrides == {}
```

`inventory-service/steps/m07/examples/quotes_app.py`:

```python
from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI(title="Quotes")


class SupplierUnavailable(Exception):
    pass


class SupplierClient:
    def cost_cents(self, sku: str) -> int:
        raise SupplierUnavailable("The real supplier is not available in this practice.")


def get_supplier() -> SupplierClient:
    return SupplierClient()


def get_today() -> date:
    return date.today()


@app.get("/quotes/{sku}")
def quote(sku: str, supplier: Annotated[SupplierClient, Depends(get_supplier)],
          today: Annotated[date, Depends(get_today)]):
    try:
        cost = supplier.cost_cents(sku)
    except SupplierUnavailable:
        raise HTTPException(503, "The supplier is not available.") from None
    return {"sku": sku, "cost_cents": cost, "date": today}
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_quotes.py
```

```text
... [100%]
3 passed
```

## Resultados esperados

La primera prueba recibió el costo del fake y una fecha fija. La segunda simuló el fallo y confirmó el 503. La tercera confirma que nada quedó atrás para otras pruebas.

## Errores comunes

Usar como clave el resultado de la función, `get_supplier()`: usa la función sin llamarla. Olvidar limpiar: otro archivo empieza a usar tu fake; la fixture limpia después de `yield`, incluso cuando la prueba falla. Un fake que no se comporta como el objeto real: mantenlo pequeño y compara sus métodos con los del real.

## Seguridad

Sin la sustitución, una prueba podría cobrar una tarjeta o enviar un mensaje. Prefiere una dependencia real que falla por defecto en desarrollo, como en este ejemplo, y nunca dejes un override en el código de la aplicación.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Sustituye `get_role` por una función que devuelve "viewer" y prueba que una salida responde 403 y que GET /products/cable ahora responde 422, porque la identidad pasa y aparece la validación. Estas dos solicitudes no llegan a la base de datos, que es el tema de la próxima lección. Limpia los overrides con una fixture.

## Resumen

Sustituye la dependencia por su función, usa un fake pequeño y limpia después.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar con TestClient](../test-client/README.es.md) · [Siguiente: Probar con una base de datos aislada](../database-tests/README.es.md)
