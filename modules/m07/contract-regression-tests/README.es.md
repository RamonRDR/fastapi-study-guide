# Pruebas de contrato y de regresión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar respuestas y el documento OpenAPI con casos esperados fijos

## Prerrequisitos

[Fixtures, factories y datos ficticios](../fixtures-and-factories/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una regresión es algo que funcionaba y dejó de funcionar. Una prueba de contrato compara la aplicación con un archivo de casos esperados, revisado por una persona y guardado en Git. Un cambio en el archivo aparece en la revisión, y así el cambio del contrato se convierte en una decisión.

Hay dos partes. Los casos fijos comparan el estado y el cuerpo de solicitudes reales. La comparación de OpenAPI encuentra una ruta eliminada, un parámetro obligatorio nuevo o un campo renombrado.

El documento OpenAPI completo cambia con cada descripción nueva o versión de biblioteca. Compara un resumen con aquello de lo que dependen los clientes: operaciones, parámetros, estados y campos.

## Ejemplos

La aplicación es `reorder_app.py`, de la primera lección de este módulo. Los casos esperados están en `contract.json`:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_contract.py`:

```python
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from reorder_app import app

client = TestClient(app)
EXPECTED = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", EXPECTED["responses"], ids=lambda case: case["path"])
def test_fixed_responses(case):
    response = client.get(case["path"])
    assert (response.status_code, response.json()) == (case["status"], case["body"])


def summarize(document):
    """Only what clients depend on, so that a new description does not break the test."""
    return {
        "operations": {f"{method.upper()} {path}": {
            "parameters": {p["name"]: [p["required"], p["schema"]["type"]] for p in operation.get("parameters", [])},
            "statuses": sorted(operation["responses"]),
        } for path, operations in document["paths"].items() for method, operation in operations.items()},
        "models": {name: sorted(document["components"]["schemas"][name]["properties"]) for name in ["ReorderOut"]},
    }


def test_openapi_did_not_change():
    assert summarize(client.get("/openapi.json").json()) == EXPECTED["openapi"]
```

`inventory-service/steps/m07/examples/contract.json`:

```json
{
  "responses": [
    {
      "path": "/reorder?quantity=5&minimum=30",
      "status": 200,
      "body": {"quantity_to_order": 30}
    },
    {
      "path": "/reorder?quantity=29&minimum=30&pack_size=4",
      "status": 200,
      "body": {"quantity_to_order": 4}
    }
  ],
  "openapi": {
    "operations": {
      "GET /reorder": {
        "parameters": {"quantity": [true, "integer"], "minimum": [true, "integer"], "pack_size": [false, "integer"]},
        "statuses": ["200", "422"]
      }
    },
    "models": {"ReorderOut": ["quantity_to_order"]}
  }
}
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_contract.py
```

```text
... [100%]
3 passed
```

## Resultados esperados

Las tres pruebas pasaron, así que la aplicación todavía responde como dice el archivo. Renombra `quantity_to_order` en el modelo y en la función, y las pruebas muestran exactamente lo que perderían los clientes.

## Errores comunes

Generar el archivo esperado a partir de la aplicación y aceptarlo sin leer: la prueba empieza a proteger el error. Poner fechas o valores aleatorios en los casos: nunca coinciden. Un archivo con cientos de casos: elige pocos, con un motivo para cada uno.

## Seguridad

El archivo esperado es público junto con el repositorio, así que debe tener solo datos ficticios. Una prueba de contrato no dice si el comportamiento es bueno; dice que cambió.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Escribe una prueba que compare las rutas y los métodos de `main.py` con un diccionario fijo, y otra para los campos obligatorios de `ProductOut`. Después añade un parámetro opcional a una ruta: decide si la prueba debería fallar.

Para comparar con la referencia, lee la carpeta `solution` y ejecuta sus pruebas:

```bash
python -m pytest -q inventory-service/steps/m07/solution
```

```text
........... [100%]
11 passed
```

## Resumen

Guarda el contrato esperado en un archivo revisado y compara aquello de lo que dependen los clientes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fixtures, factories y datos ficticios](../fixtures-and-factories/README.es.md)
