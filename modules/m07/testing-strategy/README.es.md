# Una estrategia de pruebas para APIs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir qué probar en los niveles de unidad, de API y de contrato

## Prerrequisitos

[Secretos, límites de tasa y hardening](../../m06/secrets-and-hardening/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Las pruebas dan confianza para cambiar el código. Cada nivel responde a una pregunta distinta. Una prueba de unidad comprueba una regla sin HTTP: es rápida y puede cubrir muchos casos. Una prueba de API envía una solicitud y comprueba juntas la ruta, la validación y la respuesta. Una prueba de contrato comprueba aquello de lo que dependen los clientes: nombres, tipos y estados.

Pon muchos casos en el nivel donde son baratos. Prueba la regla con muchos valores en el nivel de unidad y usa pocas pruebas de API para confirmar que la ruta llama a la regla. No repitas todos los valores en los dos.

pytest encuentra los archivos que empiezan por `test_` y ejecuta las funciones que empiezan por `test_`. Una prueba es un `assert` normal. `parametrize` ejecuta la misma prueba con varios valores.

## Ejemplos

Los tres niveles de una aplicación pequeña, en un archivo:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_strategy.py`:

```python
import pytest
from fastapi.testclient import TestClient
from reorder_app import app, quantity_to_order

client = TestClient(app)


# Unit level: many cases of the rule, without HTTP.
@pytest.mark.parametrize(("quantity", "minimum", "expected"), [(50, 30, 0), (30, 30, 0), (29, 30, 10), (5, 30, 30)])
def test_rule(quantity, minimum, expected):
    assert quantity_to_order(quantity, minimum, pack_size=10) == expected


# API level: one success and one refusal, to check the wiring and the validation.
def test_endpoint():
    response = client.get("/reorder", params={"quantity": 5, "minimum": 30})
    assert (response.status_code, response.json()) == (200, {"quantity_to_order": 30})


def test_negative_quantity_is_refused():
    assert client.get("/reorder", params={"quantity": -1, "minimum": 30}).status_code == 422


# Contract level: the names and types that clients depend on.
def test_contract():
    schema = client.get("/openapi.json").json()["components"]["schemas"]["ReorderOut"]
    assert schema["required"] == ["quantity_to_order"]
    assert schema["properties"]["quantity_to_order"]["type"] == "integer"
```

`inventory-service/steps/m07/examples/reorder_app.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Reorder")


class ReorderOut(BaseModel):
    quantity_to_order: int


def quantity_to_order(quantity: int, minimum: int, pack_size: int) -> int:
    """Whole packs needed to reach the minimum again."""
    missing = max(minimum - quantity, 0)
    return -(-missing // pack_size) * pack_size


@app.get("/reorder")
def reorder(quantity: Annotated[int, Query(ge=0)], minimum: Annotated[int, Query(ge=0)],
            pack_size: Annotated[int, Query(ge=1)] = 10) -> ReorderOut:
    return ReorderOut(quantity_to_order=quantity_to_order(quantity, minimum, pack_size))
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_strategy.py
```

```text
....... [100%]
7 passed
```

## Resultados esperados

Siete puntos son siete pruebas: cuatro casos de la regla, dos del endpoint y una del contrato. Los valores alrededor del mínimo, 30 y 29, son los más útiles, porque los errores viven en los límites.

## Errores comunes

Probar solo el camino feliz: prueba también los rechazos. Probar cómo está escrito el código, y no lo que hace: la prueba se rompe en cada refactorización. Buscar 100% de cobertura: una línea que se ejecutó no es una línea comprobada. Una prueba que nunca falló: rompe el código una vez para verla fallar.

## Seguridad

Las pruebas no deben alcanzar la producción: ninguna base de datos real, ningún servicio real, ningún dato real. Usa nombres y valores inventados.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

La función `remaining` calcula el stock después de una salida. Pruébala en el nivel de unidad con valores alrededor del límite, incluida una salida que se lleva todo. Lee su descripción para saber qué se espera. Una de tus pruebas debe fallar: ese es el error plantado. Corrígelo y mira cómo pasa la prueba.

## Resumen

Muchos casos en el nivel de unidad, pocos en la API, y el contrato para lo que ven los clientes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Probar con TestClient](../test-client/README.es.md)
