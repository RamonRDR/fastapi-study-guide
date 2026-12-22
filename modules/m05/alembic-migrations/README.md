# Migrations with Alembic

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create, apply and roll back schema migrations with Alembic

## Prerequisites

[From ORM Objects to Response Models](../orm-to-response-models/README.md), with the environment active and the terminal in the repository folder.

## Concepts

`create_all` does not change a table that already exists. A migration does: it is a small Python file, kept in Git, that takes the database from one version to the next with `upgrade` and back with `downgrade`.

Each file names the previous one in `down_revision`, which forms a chain. Alembic records in the table `alembic_version` where the database is, and runs only what is missing.

`env.py` connects Alembic to your engine and to `Base.metadata`. With that, `revision --autogenerate` compares the models with the database and writes a draft of the migration, and `check` tells whether something is still missing.

## Examples

The final model, the file `env.py` and the first migration. The folder also has the configuration in `alembic.ini` and two more migrations, which are the subject of the next lesson:

The example is the file `inventory-service/steps/m05/examples/catalog.py`:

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

Run these commands in this order. Each one is followed by its output:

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

## Expected results

The database went up one step, then to the last version, and finally back to empty. `check` compared the three migrations with the model and found no difference. All of it happened in the file `migrations.db`.

## Common errors

Editing a migration that others have already applied: their database will not run it again, so create a new one. Trusting the draft without reading it: autogenerate sees a renamed column as one removed and one added, which loses the data, and it does not see changes in check constraints. Table already exists: the database was created with `create_all`; in practice, delete the file and start with the migrations.

## Safety

`downgrade` can delete columns and tables with everything in them. Before migrating real data, make a backup and try the migration on a copy. On SQLite, a migration that fails halfway may leave part of the changes.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Copy the folder `inventory-service/steps/m05/examples/migrations` into `start` and delete the files in its `versions` folder. In `env.py`, import `engine` from your `database.py` and `Base` from your `models.py`, instead of creating them there. Remove `create_all` from the lifespan, delete `inventory.db` and run:

```bash
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini revision --autogenerate --rev-id 0001 -m "create product and movement"
python -m alembic -c inventory-service/steps/m05/start/migrations/alembic.ini upgrade head
```

Read the generated file before the second command, and then create a product to test.

## Summary

The models say how the database should be, and the migrations, versioned in Git, take it there.

## Navigation

[Guide](../../../README.md) · [Previous: From ORM Objects to Response Models](../orm-to-response-models/README.md) · [Next: Evolving Data Safely](../data-evolution/README.md)
