# Revisar un cambio de contrato

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar dos documentos OpenAPI y clasificar cada cambio como compatible o como ruptura

## Prerrequisitos

[Personalizar el documento OpenAPI](../customizing-openapi/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un cambio es compatible cuando los clientes que existen hoy siguen funcionando sin cambiar nada. Es incompatible cuando alguno de ellos se detiene.

En lo que el cliente envía, pedir más rompe: un parámetro obligatorio nuevo, un límite menor. En lo que el cliente recibe, dar menos rompe: un campo eliminado, otro tipo, otra unidad. Añadir un parámetro opcional, un campo en la respuesta o una operación es normalmente compatible.

Algunos cambios no aparecen en el documento: otro orden, otro significado, un estado que ahora ocurre. Una herramienta encuentra el primer grupo, y una persona revisa el segundo.

## Ejemplos

El ejemplo tiene dos versiones de una API y una función pequeña que compara sus documentos:

El ejemplo es el archivo `inventory-service/steps/m09/examples/contract_review.py`:

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

old, new = FastAPI(version="1.0.0"), FastAPI(version="1.1.0")


class OldProduct(BaseModel):
    sku: str
    price: float


class NewProduct(BaseModel):
    sku: str
    price_cents: int
    currency: str = "BRL"


@old.get("/products", operation_id="list")
def old_list(limit: int = 20) -> list[OldProduct]: ...


@old.delete("/products", operation_id="clear")
def old_clear(): ...


@new.get("/products", operation_id="list")
def new_list(warehouse: str, limit: int = 20, offset: Annotated[int, Query()] = 0) -> list[NewProduct]: ...


@new.get("/warehouses", operation_id="warehouses")
def new_warehouses() -> list[str]: ...


def operations(document):
    return {f"{method.upper()} {path}": operation
            for path, methods in document["paths"].items() for method, operation in methods.items()}


def answer_fields(document, operation):
    schema = operation["responses"]["200"]["content"]["application/json"]["schema"]
    name = schema.get("items", schema).get("$ref", "").rpartition("/")[2]
    return set(document["components"]["schemas"][name]["properties"]) if name else set()


def review(before, after):
    """Return each change with True for compatible and False for breaking."""
    was, now = operations(before), operations(after)
    changes = [(f"{name}: operation removed", False) for name in was.keys() - now.keys()]
    changes += [(f"{name}: operation added", True) for name in now.keys() - was.keys()]
    for name in was.keys() & now.keys():
        old_parameters = {p["name"]: p["required"] for p in was[name].get("parameters", [])}
        new_parameters = {p["name"]: p["required"] for p in now[name].get("parameters", [])}
        changes += [(f"{name}: parameter {p} removed", False) for p in old_parameters.keys() - new_parameters.keys()]
        for parameter, required in new_parameters.items():
            if required and not old_parameters.get(parameter, False):
                changes.append((f"{name}: parameter {parameter} is now required", False))
            elif parameter not in old_parameters:
                changes.append((f"{name}: optional parameter {parameter} added", True))
        old_fields, new_fields = answer_fields(before, was[name]), answer_fields(after, now[name])
        changes += [(f"{name}: field {field} removed", False) for field in old_fields - new_fields]
        changes += [(f"{name}: field {field} added", True) for field in new_fields - old_fields]
    return sorted(changes)


app = FastAPI(title="Contract review")


@app.get("/review")
def show_review():
    changes = review(old.openapi(), new.openapi())
    return {"breaking": [text for text, compatible in changes if not compatible],
            "compatible": [text for text, compatible in changes if compatible]}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn contract_review:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/review
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"breaking":["DELETE /products: operation removed","GET /products: field price removed","GET /products: parameter warehouse is now required"],"compatible":["GET /products: field currency added","GET /products: field price_cents added","GET /products: optional parameter offset added","GET /warehouses: operation added"]}
```

Hay tres cambios incompatibles y cuatro compatibles. El cambio de `price` por `price_cents` aparece como un campo eliminado y otro añadido: para quien lee `price`, se rompió. Esta función pequeña compara operaciones, parámetros y los nombres de los campos; no ve tipos ni límites.

## Errores comunes

Pensar que añadir es siempre compatible: un valor nuevo en un enum sorprende a quien trata cada valor. Cambiar el tipo de un campo y mantener el nombre: eso es incompatible, y esta función no lo ve. Revisar solo el código: pide la comparación del documento en cada revisión.

## Seguridad

Eliminar un campo que filtraba un secreto es incompatible y debe hacerse de inmediato. La seguridad va antes que la compatibilidad; después avisa a los clientes.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Tu próximo cambio es sustituir `price` en float por `price_cents` en entero. Escribe si es compatible, a quién afecta y qué dos pasos evitarían romper a alguien. Las próximas lecciones aplican esa decisión.

## Resumen

Pedir más o dar menos rompe clientes; compara los dos documentos antes de decidir.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Personalizar el documento OpenAPI](../customizing-openapi/README.es.md) · [Siguiente: Estrategias de versionado de API](../versioning-strategies/README.es.md)
