# Probar con una base de datos aislada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar pruebas contra una base de datos SQLite aislada que se reinicia entre pruebas

## Prerrequisitos

[Sobrescritura de dependencias](../dependency-overrides/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una prueba con base de datos necesita un inicio conocido. La forma más simple es una base nueva para cada prueba. SQLite en memoria se crea en milisegundos y desaparece al final.

En memoria, cada conexión tendría su propia base. `StaticPool` mantiene una sola conexión, compartida por la prueba y la aplicación, y `check_same_thread` permite que FastAPI la use en sus hilos.

El override de `get_session` da una sesión nueva a cada solicitud, como en producción. La prueba mira el resultado con otra sesión, así que ve solo lo que realmente se guardó.

## Ejemplos

La aplicación es parecida a la del módulo M05. Las pruebas nunca abren `practice.db`:

El ejemplo es el archivo `inventory-service/steps/m07/examples/test_stock.py`:

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from stock_app import Base, Product, app, get_session


@pytest.fixture
def engine():
    # A new database in memory for each test. StaticPool keeps its only connection open.
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Product(sku="CBL-001", quantity=5))
        session.commit()
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine):
    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_exit_is_saved(client, engine):
    assert client.post("/products/CBL-001/exits/2").json() == {"sku": "CBL-001", "quantity": 3}
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 3


def test_each_test_starts_with_the_same_data(client):
    assert client.get("/products").json() == [{"sku": "CBL-001", "quantity": 5}]


def test_refused_exit_changes_nothing(client, engine):
    response = client.post("/products/CBL-001/exits/6")
    assert (response.status_code, response.json()) == (409, {"detail": "There is not enough stock."})
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 5


def test_negative_exit_is_not_an_entry(client):
    assert client.post("/products/CBL-001/exits/-2").status_code == 422
    assert client.get("/products").json() == [{"sku": "CBL-001", "quantity": 5}]
```

`inventory-service/steps/m07/examples/stock_app.py`:

```python
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path
from sqlalchemy import CheckConstraint, create_engine, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

app = FastAPI(title="Stock")
engine = create_engine("sqlite:///practice.db")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    __table_args__ = (CheckConstraint("quantity >= 0", name="quantity_not_negative"),)
    sku: Mapped[str] = mapped_column(primary_key=True)
    quantity: Mapped[int]


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session


Database = Annotated[Session, Depends(get_session)]


@app.get("/products")
def list_products(session: Database):
    return [{"sku": p.sku, "quantity": p.quantity} for p in session.scalars(select(Product).order_by(Product.sku))]


@app.post("/products/{sku}/exits/{quantity}")
def take(sku: str, quantity: Annotated[int, Path(ge=1)], session: Database):
    product = session.get(Product, sku)
    if product is None:
        raise HTTPException(404, "Product not found.")
    product.quantity -= quantity
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "There is not enough stock.") from None
    return {"sku": sku, "quantity": product.quantity}
```

Ejecuta las pruebas. No hace falta ningún servidor. La salida está debajo del comando; pytest también muestra el tiempo:

```bash
python -m pytest -q inventory-service/steps/m07/examples/test_stock.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

La primera prueba sacó 2 unidades, y la segunda todavía encontró 5: cada una recibió su propia base. La tercera confirma que la salida rechazada no cambió nada, y la última, que una salida negativa no se acepta como entrada.

## Errores comunes

El error "no such table": las tablas se crearon en otra conexión; usa `StaticPool`. Comprobar con la misma sesión de la solicitud: puede mostrar un objeto que no se guardó. Compartir una base entre pruebas: el orden empieza a importar.

## Seguridad

El error peligroso es una prueba que borra datos de producción. La dirección de la base de prueba es fija en la fixture, y ninguna prueba lee la dirección de la aplicación. SQLite acepta algunas cosas que otra base rechaza, así que ejecuta parte de las pruebas en la misma base que usa producción.

## Actividad guiada

Trabaja en la carpeta `inventory-service/steps/m07/start`. La aplicación está en `main.py` y tiene un error plantado; no lo corrijas antes de que una prueba lo encuentre. Escribe tus pruebas en `test_inventory.py`, que ya tiene la primera, y ejecútalas con este comando:

```bash
python -m pytest -q inventory-service/steps/m07/start
```

Crea las fixtures `engine` y `client` para `main.py`. No uses `with TestClient(app)`, porque el lifespan crearía las tablas en el archivo real. Prueba que una salida se guarda y que una salida rechazada no cambia nada.

## Resumen

Una base nueva para cada prueba, y otra sesión para comprobar lo que se guardó.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Sobrescritura de dependencias](../dependency-overrides/README.es.md) · [Siguiente: Probar autenticación y autorización](../testing-auth/README.es.md)
