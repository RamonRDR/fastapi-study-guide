# Una sesión por solicitud

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Proporcionar una sesión por solicitud con una dependencia con yield y cerrarla siempre

## Prerrequisitos

[Modelos ORM declarativos](../orm-models/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una sesión es el área de trabajo del ORM. Carga objetos, nota los cambios y los envía a la base de datos en una transacción. El engine es uno para toda la aplicación; la sesión es corta y pertenece a una solicitud.

La dependencia con `yield` encaja aquí: abre la sesión, la entrega a la ruta y, al final, `with` la cierra y devuelve la conexión al conjunto, incluso después de un error. Lo que no se confirmó con `commit` se deshace.

`SessionDep` da un nombre a la declaración. Los siguientes ejemplos de este módulo reutilizan el archivo `database.py`.

## Ejemplos

La ruta recibe la sesión y solo hace su consulta:

El ejemplo es el archivo `inventory-service/steps/m05/examples/session_per_request.py`:

```python
from fastapi import FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]


app = FastAPI(title="Session per request", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m"),
    Product(sku="LMP-001", name="Desk lamp"),
]))


@app.get("/products/{sku}")
def read_product(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return {"id": product.id, "sku": product.sku, "name": product.name}
```

`inventory-service/steps/m05/examples/database.py`:

```python
"""Engine, base class and session shared by the next examples."""
import os
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends
from sqlalchemy import MetaData, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))
SessionLocal = sessionmaker(engine)


class Base(DeclarativeBase):
    pass


@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, record):
    connection.execute("PRAGMA foreign_keys = ON")


def get_session():
    with SessionLocal() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def practice_tables(make_rows):
    """Lifespan for practice only: every start deletes all tables and creates the rows again."""
    @asynccontextmanager
    async def lifespan(app):
        old = MetaData()
        old.reflect(engine)
        old.drop_all(engine)
        Base.metadata.create_all(engine)
        with SessionLocal.begin() as session:
            session.add_all(make_rows())
        yield
        engine.dispose()
    return lifespan
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn session_per_request:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/products/CBL-001
curl http://127.0.0.1:8000/products/LMP-001
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m"}

200 application/json
{"id":2,"sku":"LMP-001","name":"Desk lamp"}

404 application/json
{"detail":"Product not found."}
```

Cada solicitud tuvo su propia sesión. En el 404, `HTTPException` terminó la ruta y la sesión se cerró de la misma forma.

## Errores comunes

Una sesión global para todos: las solicitudes mezclan sus cambios, y la sesión no es segura para uso simultáneo. Olvidar `commit` después de escribir: la respuesta parece correcta, pero el dato no se guarda. Abrir una sesión dentro de cada función: las partes de una operación dejan de compartir la misma transacción.

## Seguridad

SQLite comprueba las claves foráneas solo cuando se lo pedimos, en cada conexión; ese es el motivo del PRAGMA en `database.py`. La función `practice_tables` borra todas las tablas cuando el servidor inicia: es solo para estos ejemplos y no debe ir a una aplicación real.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Pon `SessionLocal`, `get_session` y `SessionDep` en tu `database.py`, con el PRAGMA de las claves foráneas. Haz que GET /products/{sku} lea el producto mediante la sesión. La tabla todavía está vacía, así que espera 404.

## Resumen

Un engine por aplicación, una sesión por solicitud, siempre cerrada por la dependencia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Modelos ORM declarativos](../orm-models/README.es.md) · [Siguiente: CRUD con select, insert, update y delete](../crud-statements/README.es.md)
