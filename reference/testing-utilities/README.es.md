# Utilidades de prueba

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar las entradas de la categoría Utilidades de prueba por finalidad, firma, ejemplo y la lección que enseña el tema

## Cómo usar esta página

Cada entrada tiene la finalidad, una firma con las opciones más útiles, un ejemplo y la lección que enseña el tema. Los ejemplos son completos: copia uno a un archivo y ejecútalo. Cuando no se imprime nada, todo `assert` es verdadero. Una función cuyo nombre empieza con `test_` se ejecuta con `python -m pytest`.

## TestClient

Llama a la aplicación sin un servidor. Funciona en funciones normales, también para rutas async.

Firma:

```text
TestClient(app, base_url=..., raise_server_exceptions=..., headers=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}


response = TestClient(app).get("/health")
assert (response.status_code, response.json()) == (200, {"status": "ok"})
```

Lección: [Probar con TestClient](../../modules/m07/test-client/README.es.md)

## dependency_overrides

Sustituye una dependencia en las pruebas. La clave es la función original. Limpia el diccionario después de cada prueba.

Firma:

```text
app.dependency_overrides[original] = replacement
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def get_user():
    return "real user"


@app.get("/me")
def me(user: Annotated[str, Depends(get_user)]):
    return user


client = TestClient(app)
app.dependency_overrides[get_user] = lambda: "test user"
assert client.get("/me").json() == "test user"
app.dependency_overrides.clear()
assert client.get("/me").json() == "real user"
```

Lección: [Sobrescritura de dependencias](../../modules/m07/dependency-overrides/README.es.md)

## raise_server_exceptions

De forma predeterminada, un error inesperado aparece en la prueba. Con `False`, la prueba ve el 500 que recibiría el cliente.

Firma:

```text
TestClient(app, raise_server_exceptions=...)
```

```python
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/fail")
def fail():
    raise RuntimeError("broken")


with pytest.raises(RuntimeError):
    TestClient(app).get("/fail")
assert TestClient(app, raise_server_exceptions=False).get("/fail").status_code == 500
```

Lección: [Probar con TestClient](../../modules/m07/test-client/README.es.md)

## pytest.fixture

Prepara lo que una prueba necesita y lo entrega por el nombre del parámetro. El código después de `yield` hace la limpieza.

Firma:

```text
@pytest.fixture
```

```python
import pytest


@pytest.fixture
def stock():
    data = {"CBL-001": 5}
    yield data
    data.clear()


def test_stock(stock):
    assert stock["CBL-001"] == 5
```

Lección: [Fixtures, factories y datos ficticios](../../modules/m07/fixtures-and-factories/README.es.md)

## pytest.mark.parametrize

Ejecuta la misma prueba con varios valores. Cada valor aparece como una prueba separada en el resultado.

Firma:

```text
@pytest.mark.parametrize(names, values)
```

```python
import pytest


@pytest.mark.parametrize(("quantity", "valid"), [(0, False), (1, True), (1000, True)])
def test_quantity(quantity, valid):
    assert (0 < quantity <= 1000) == valid
```

Lección: [Fixtures, factories y datos ficticios](../../modules/m07/fixtures-and-factories/README.es.md)

## pytest.raises

Comprueba que el código lanza una excepción. La prueba falla cuando no se lanza nada.

Firma:

```text
raises(expected_exception, match=...)
```

```python
import pytest


def reserve(available, amount):
    if amount > available:
        raise ValueError("not enough stock")


with pytest.raises(ValueError, match="stock"):
    reserve(available=2, amount=3)
```

Solo en esta referencia. Lección relacionada: [Una estrategia de pruebas para APIs](../../modules/m07/testing-strategy/README.es.md)

## In-memory database

Crea una base de datos solo para la prueba. StaticPool mantiene una conexión, porque cada conexión nueva tendría una base de datos vacía.

Firma:

```text
create_engine("sqlite://", poolclass=StaticPool)
```

```python
from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool

engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE product (sku TEXT)"))
with engine.connect() as connection:
    assert connection.execute(text("SELECT count(*) FROM product")).scalar() == 0
engine.dispose()
```

Lección: [Probar con una base de datos aislada](../../modules/m07/database-tests/README.es.md)

## monkeypatch

Cambia una variable de entorno o un atributo durante una prueba y deshace el cambio al final.

Firma:

```text
monkeypatch.setenv(name, value)
```

```python
import os


def test_page_size(monkeypatch):
    monkeypatch.setenv("INVENTORY_PAGE_SIZE", "50")
    assert os.environ["INVENTORY_PAGE_SIZE"] == "50"
```

Solo en esta referencia. Lección relacionada: [Fixtures, factories y datos ficticios](../../modules/m07/fixtures-and-factories/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Middleware](../middleware/README.es.md) · [Siguiente: Patrones de SQLAlchemy](../sqlalchemy-patterns/README.es.md)
