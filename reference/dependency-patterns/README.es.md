# Patrones de dependencias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Patrones de dependencias por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## Depends

Llama a una función antes de la ruta y entrega el resultado a la ruta. Los parámetros de la función se leen de la solicitud.

Firma:

```text
Depends(dependency, use_cache=...)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def page(limit: int = 20, offset: int = 0):
    return {"limit": limit, "offset": offset}


@app.get("/products")
def list_products(page: Annotated[dict, Depends(page)]):
    return page


assert TestClient(app).get("/products?offset=40").json() == {"limit": 20, "offset": 40}
```

Lección: [Inyección de dependencias con Depends](../../modules/m03/dependency-injection/README.es.md)

## Annotated alias

Da un nombre a un tipo con su dependencia, para que las rutas no la repitan.

Firma:

```text
Annotated[Type, Depends(function)]
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def get_warehouse() -> str:
    return "main"


Warehouse = Annotated[str, Depends(get_warehouse)]


@app.get("/warehouse")
def read_warehouse(warehouse: Warehouse):
    return warehouse


assert TestClient(app).get("/warehouse").json() == "main"
```

Lección: [Subdependencias, caché y alias con Annotated](../../modules/m03/sub-dependencies/README.es.md)

## Dependency with yield

Abre un recurso antes de la ruta y lo cierra después, incluso cuando hay un error. Usa `finally` para cerrar.

Firma:

```text
yield resource
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
events = []


def get_connection():
    events.append("open")
    try:
        yield "connection"
    finally:
        events.append("close")


@app.get("/stock")
def read_stock(connection: Annotated[str, Depends(get_connection)]):
    events.append("route")


TestClient(app).get("/stock")
assert events == ["open", "route", "close"]
```

Lección: [Dependencias de clase y dependencias con yield](../../modules/m03/class-and-yield-dependencies/README.es.md)

## Class as a dependency

Crea un objeto de la clase para cada solicitud. Con los paréntesis vacíos, FastAPI usa el tipo del parámetro.

Firma:

```text
Depends()
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


class Page:
    def __init__(self, number: int = 1, size: int = 20):
        self.offset = (number - 1) * size


@app.get("/products")
def list_products(page: Annotated[Page, Depends()]):
    return page.offset


assert TestClient(app).get("/products?number=3").json() == 40
```

Lección: [Dependencias de clase y dependencias con yield](../../modules/m03/class-and-yield-dependencies/README.es.md)

## Dependency with settings

Una función que recibe una configuración y devuelve la dependencia. Así, la misma regla funciona con valores diferentes.

Firma:

```text
Depends(factory(value))
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def require_version(minimum: int):
    def check(x_client_version: Annotated[int, Header()]):
        if x_client_version < minimum:
            raise HTTPException(426, "Update the client.")

    return check


@app.get("/report", dependencies=[Depends(require_version(2))])
def read_report():
    return "ok"


client = TestClient(app)
assert client.get("/report", headers={"X-Client-Version": "2"}).json() == "ok"
assert client.get("/report", headers={"X-Client-Version": "1"}).status_code == 426
```

Lección: [Scopes y autorización por roles](../../modules/m06/scopes-and-roles/README.es.md)

## dependencies in the route or router

Ejecuta una dependencia para todas las rutas del router, cuando las rutas no necesitan el resultado.

Firma:

```text
APIRouter(dependencies=[Depends(function)])
```

```python
from fastapi import APIRouter, Depends, FastAPI
from fastapi.testclient import TestClient

calls = []
router = APIRouter(prefix="/stock", dependencies=[Depends(lambda: calls.append("checked"))])


@router.get("")
def read_stock():
    return []


app = FastAPI()
app.include_router(router)
assert TestClient(app).get("/stock").json() == []
assert calls == ["checked"]
```

Lección: [Organizar con APIRouter](../../modules/m03/routers/README.es.md)

## Cache of the dependency

En una solicitud, la misma dependencia se ejecuta solo una vez, aunque se use en varios lugares. `use_cache=False` la ejecuta cada vez.

Firma:

```text
Depends(dependency, use_cache=False)
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
calls = []


def number():
    calls.append(1)
    return len(calls)


@app.get("/cached")
def cached(a: Annotated[int, Depends(number)], b: Annotated[int, Depends(number)]):
    return [a, b]


@app.get("/fresh")
def fresh(a: Annotated[int, Depends(number)], b: Annotated[int, Depends(number, use_cache=False)]):
    return [a, b]


client = TestClient(app)
assert client.get("/cached").json() == [1, 1]
assert client.get("/fresh").json() == [2, 3]
```

Lección: [Subdependencias, caché y alias con Annotated](../../modules/m03/sub-dependencies/README.es.md)

## Settings with lru_cache

Lee las configuraciones una vez y comparte el objeto. En las pruebas, limpia la caché o sustituye la dependencia.

Firma:

```text
lru_cache
```

```python
import os
from functools import lru_cache


@lru_cache
def get_settings():
    return {"page_size": int(os.environ.get("INVENTORY_PAGE_SIZE", "20"))}


assert get_settings() is get_settings()
get_settings.cache_clear()
```

Lección: [Configuración y variables de entorno](../../modules/m03/settings/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de campos de Pydantic](../pydantic-field-options/README.es.md) · [Siguiente: Clases de respuesta](../response-classes/README.es.md)
