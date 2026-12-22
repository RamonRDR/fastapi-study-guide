# Migraciones con Alembic

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear, aplicar y revertir migraciones de esquema con Alembic

## Prerrequisitos

[De objetos ORM a modelos de respuesta](../orm-to-response-models/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

`create_all` no cambia una tabla que ya existe. Una migración sí: es un pequeño archivo Python, guardado en Git, que lleva la base de datos de una versión a la siguiente con `upgrade` y de vuelta con `downgrade`.

Cada archivo nombra al anterior en `down_revision`, lo que forma una cadena. Alembic registra en la tabla `alembic_version` en qué punto está la base de datos y ejecuta solo lo que falta.

`env.py` conecta Alembic con tu engine y con `Base.metadata`. Con eso, `revision --autogenerate` compara los modelos con la base de datos y escribe un borrador de la migración, y `check` dice si todavía falta algo.

## Ejemplos

El modelo final, el archivo `env.py` y la primera migración. La carpeta también tiene la configuración en `alembic.ini` y dos migraciones más, que son el tema de la siguiente lección:

El ejemplo es el archivo `inventory-service/steps/m05/examples/catalog.py`:

```python
"""The tables that the application needs after the last migration."""
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    price_cents: Mapped[int]
```

`inventory-service/steps/m05/examples/migrations/env.py`:

```python
"""Alembic runs this file for every command."""
import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine

from catalog import Base

fileConfig(context.config.config_file_name)
engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///migrations.db"))

with engine.connect() as connection:
    # SQLite cannot change most columns in place, so batch mode copies the table.
    context.configure(connection=connection, target_metadata=Base.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
```

`inventory-service/steps/m05/examples/migrations/versions/0001_create_product.py`:

```python
"""create product"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade() -> None:
    product = op.create_table(
        "product",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.Column("price", sa.Float(), nullable=False),
    )
    # Practice rows, so that the next migrations have data to keep.
    op.bulk_insert(product, [{"name": "USB-C cable 1 m", "price": 12.9}, {"name": "Desk lamp", "price": 89.9}])


def downgrade() -> None:
    op.drop_table("product")
```

Ejecuta estos comandos en este orden. Cada uno va seguido de su salida:

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade 0001
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade  -> 0001, create product
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini current
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
0001
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini upgrade head
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running upgrade 0001 -> 0002, add price_cents and fill it from price
INFO [alembic.runtime.migration] Running upgrade 0002 -> 0003, require price_cents and remove price
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini check
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
No new upgrade operations detected.
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini history
```

```text
0002 -> 0003 (head), require price_cents and remove price
0001 -> 0002, add price_cents and fill it from price
<base> -> 0001, create product
```

```bash
python -m alembic -c inventory-service/steps/m05/examples/migrations/alembic.ini downgrade base
```

```text
INFO [alembic.runtime.migration] Context impl SQLiteImpl.
INFO [alembic.runtime.migration] Will assume non-transactional DDL.
INFO [alembic.runtime.migration] Running downgrade 0003 -> 0002, require price_cents and remove price
INFO [alembic.runtime.migration] Running downgrade 0002 -> 0001, add price_cents and fill it from price
INFO [alembic.runtime.migration] Running downgrade 0001 -> , create product
```

## Resultados esperados

La base de datos subió un paso, luego llegó a la última versión y, por fin, volvió a quedar vacía. `check` comparó las tres migraciones con el modelo y no encontró diferencias. Todo ocurrió en el archivo `migrations.db`.

## Errores comunes

Editar una migración que otras personas ya aplicaron: su base de datos no la ejecutará de nuevo, así que crea una nueva. Confiar en el borrador sin leerlo: autogenerate ve una columna renombrada como una eliminada y otra añadida, lo que pierde los datos, y no ve cambios en las restricciones check. Table already exists: la base de datos se creó con `create_all`; en la práctica, borra el archivo y empieza por las migraciones.

## Seguridad

`downgrade` puede borrar columnas y tablas con todo lo que contienen. Antes de migrar datos reales, haz una copia de seguridad y prueba la migración en una copia. En SQLite, una migración que falla a la mitad puede dejar parte de los cambios.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m05/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Copia la carpeta `inventory-service/steps/m05/examples/migrations` dentro de `start` y borra los archivos de su carpeta `versions`. En `env.py`, importa `engine` de tu `database.py` y `Base` de tu `models.py`, en lugar de crearlos allí. Quita `create_all` del lifespan, borra `inventory.db` y ejecuta:

```bash
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini revision --autogenerate --rev-id 0001 -m "create product and movement"
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini upgrade head
```

Lee el archivo generado antes del segundo comando y después crea un producto para probar.

## Resumen

Los modelos dicen cómo debe ser la base de datos, y las migraciones, versionadas en Git, la llevan hasta ahí.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: De objetos ORM a modelos de respuesta](../orm-to-response-models/README.es.md) · [Siguiente: Evolucionar datos con seguridad](../data-evolution/README.es.md)
