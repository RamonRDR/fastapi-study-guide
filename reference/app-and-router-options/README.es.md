# Opciones de aplicación y router

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Opciones de aplicación y router por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## title, version, summary

Describe la API en el documento. `version` es la versión de tu API, no de OpenAPI.

Firma:

```text
FastAPI(title=..., version=..., summary=..., description=...)
```

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory", version="1.4.0", summary="Stock of a fictional store.")
assert app.openapi()["info"] == {"title": "Inventory", "summary": "Stock of a fictional store.", "version": "1.4.0"}
```

Lección: [Personalizar el documento OpenAPI](../../modules/m09/customizing-openapi/README.es.md)

## lifespan

Ejecuta código antes de la primera solicitud y después de la última. En las pruebas, solo se ejecuta dentro de `with TestClient(app)`.

Firma:

```text
FastAPI(lifespan=...)
```

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.testclient import TestClient

events = []


@asynccontextmanager
async def lifespan(app: FastAPI):
    events.append("start")
    yield
    events.append("stop")


with TestClient(FastAPI(lifespan=lifespan)):
    assert events == ["start"]
assert events == ["start", "stop"]
```

Lección: [Lifespan: arranque y cierre](../../modules/m03/lifespan/README.es.md)

## docs_url, redoc_url, openapi_url

Cambia o desactiva las páginas de documentación. Ocultarlas no protege las rutas.

Firma:

```text
FastAPI(docs_url=..., redoc_url=..., openapi_url=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

client = TestClient(FastAPI(docs_url="/help", redoc_url=None))
assert client.get("/help").status_code == 200
assert client.get("/docs").status_code == 404
assert client.get("/redoc").status_code == 404
```

Solo en esta referencia. Lección relacionada: [Documentación interactiva: Swagger UI y ReDoc](../../modules/m00/interactive-docs/README.es.md)

## APIRouter

Agrupa rutas en otro archivo. El prefijo empieza con una barra y no termina con una.

Firma:

```text
APIRouter(prefix=..., tags=..., dependencies=..., responses=..., deprecated=...)
```

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/{sku}")
def read_product(sku: str):
    return sku


app = FastAPI()
app.include_router(router)
assert TestClient(app).get("/products/CBL-001").json() == "CBL-001"
```

Lección: [Organizar con APIRouter](../../modules/m03/routers/README.es.md)

## include_router

Añade las rutas del router a la aplicación. Otro prefijo aquí es útil para versiones.

Firma:

```text
include_router(router, prefix=..., tags=..., dependencies=...)
```

```python
from fastapi import APIRouter, FastAPI

router = APIRouter()


@router.get("/products")
def list_products():
    return []


app = FastAPI()
app.include_router(router, prefix="/v1")
app.include_router(router, prefix="/v2")
assert list(app.openapi()["paths"]) == ["/v1/products", "/v2/products"]
```

Lección: [Estrategias de versionado de API](../../modules/m09/versioning-strategies/README.es.md)

## response_model

Valida, filtra y documenta la respuesta. El tipo de retorno hace lo mismo; usa la opción cuando los tipos sean diferentes.

Firma:

```text
get(path, response_model=..., response_model_exclude_unset=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class ProductOut(BaseModel):
    sku: str


@app.get("/product", response_model=ProductOut)
def read_product():
    return {"sku": "CBL-001", "cost_cents": 700}


assert TestClient(app).get("/product").json() == {"sku": "CBL-001"}
```

Lección: [Filtrar la salida con response_model](../../modules/m02/response-model/README.es.md)

## summary, description, tags

Describe la operación. Sin ellos, FastAPI usa el nombre y la docstring de la función.

Firma:

```text
get(path, summary=..., description=..., tags=..., operation_id=...)
```

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/stock", tags=["stock"])
def read_stock():
    """Units of each product."""


operation = app.openapi()["paths"]["/stock"]["get"]
assert (operation["summary"], operation["description"]) == ("Read Stock", "Units of each product.")
```

Lección: [Documentar operaciones](../../modules/m09/documenting-operations/README.es.md)

## deprecated

Marca la operación en el documento. Todavía funciona: anuncia el fin también en los headers.

Firma:

```text
get(path, deprecated=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/old", deprecated=True)
def old():
    return "still works"


assert app.openapi()["paths"]["/old"]["get"]["deprecated"] is True
assert TestClient(app).get("/old").json() == "still works"
```

Lección: [Deprecación y sunset](../../modules/m09/deprecation/README.es.md)

## include_in_schema

Deja una ruta fuera del documento. Quien conoce la dirección todavía puede llamarla.

Firma:

```text
get(path, include_in_schema=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/internal", include_in_schema=False)
def internal():
    return "visible to anyone"


assert app.openapi()["paths"] == {}
assert TestClient(app).get("/internal").status_code == 200
```

Lección: [Cómo FastAPI genera OpenAPI](../../modules/m09/openapi-generation/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Utilidades de seguridad](../security-utilities/README.es.md) · [Siguiente: Middleware](../middleware/README.es.md)
