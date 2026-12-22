# Modelos ORM declarativos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mapear tablas con modelos declarativos tipados y columnas Mapped

## Prerrequisitos

[SQLite y SQLAlchemy 2.x](../sqlite-and-sqlalchemy/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

El ORM permite describir cada tabla como una clase. Todas heredan de una `Base`, y `Base.metadata` reúne las tablas.

`Mapped[int]` da el tipo de la columna. `Mapped[str | None]` permite NULL; sin `None`, la columna es NOT NULL. `mapped_column` añade los detalles: clave primaria, tamaño, unicidad, valor por defecto.

`CheckConstraint` escribe una regla en la propia base de datos. Pydantic valida lo que entra por la API; la restricción protege la tabla de todos los demás caminos.

## Ejemplos

Un modelo para un estante y dos rutas que preguntan a la base de datos qué se creó:

El ejemplo es el archivo `inventory-service/steps/m05/examples/orm_models.py`:

```python
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import CheckConstraint, String, create_engine, inspect
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))


class Base(DeclarativeBase):
    pass


class Shelf(Base):
    __tablename__ = "shelf"
    __table_args__ = (CheckConstraint("capacity > 0", name="ck_shelf_capacity"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)
    capacity: Mapped[int] = mapped_column(default=50)
    note: Mapped[str | None]


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    engine.dispose()


app = FastAPI(title="ORM models", lifespan=lifespan)


@app.get("/columns")
def read_columns():
    return [{"name": column["name"], "type": str(column["type"]), "nullable": column["nullable"]}
            for column in inspect(engine).get_columns("shelf")]


@app.get("/constraints")
def read_constraints():
    found = inspect(engine)
    return {
        "primaryKey": found.get_pk_constraint("shelf")["constrained_columns"],
        "unique": [item["column_names"] for item in found.get_unique_constraints("shelf")],
        "check": [item["sqltext"] for item in found.get_check_constraints("shelf")],
    }
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn orm_models:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl http://127.0.0.1:8000/columns
curl http://127.0.0.1:8000/constraints
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
[{"name":"id","type":"INTEGER","nullable":false},{"name":"code","type":"VARCHAR(10)","nullable":false},{"name":"capacity","type":"INTEGER","nullable":false},{"name":"note","type":"VARCHAR","nullable":true}]

200 application/json
{"primaryKey":["id"],"unique":[["code"]],"check":["capacity > 0"]}
```

La base de datos confirma el modelo: solo `note` acepta NULL, `code` es único y la comprobación de `capacity` existe en la tabla. `capacity` tiene el valor por defecto 50, pero ese valor es de Python y no aparece en la tabla.

## Errores comunes

Cambiar el modelo y esperar que la tabla cambie: `create_all` crea las tablas que faltan y nunca altera una existente, que es el trabajo de las migraciones. Una clase sin clave primaria: SQLAlchemy la rechaza. Usar el modelo del ORM como cuerpo de la solicitud: conserva modelos de Pydantic para la API.

## Seguridad

Repite en la base de datos las reglas importantes. Una comprobación solo en el código puede evitarla un script, otro servicio o dos solicitudes al mismo tiempo.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Crea `models.py` con `Base` y `Product`: `id`, `sku` con tamaño 7 y único, `name` con tamaño 80 y `quantity` con una comprobación que rechaza valores negativos. Crea las tablas en el lifespan con `Base.metadata.create_all(engine)`.

## Resumen

Una clase por tabla, `Mapped` para tipos y NULL, y restricciones para las reglas que deben cumplirse siempre.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: SQLite y SQLAlchemy 2.x](../sqlite-and-sqlalchemy/README.es.md) · [Siguiente: Una sesión por solicitud](../session-per-request/README.es.md)
