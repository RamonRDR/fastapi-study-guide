# Declarative ORM Models

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Map tables with typed declarative models and Mapped columns

## Prerequisites

[SQLite and SQLAlchemy 2.x](../sqlite-and-sqlalchemy/README.md), with the environment active and the terminal in the repository folder.

## Concepts

The ORM lets you describe each table as a class. All of them inherit from one `Base`, and `Base.metadata` collects the tables.

`Mapped[int]` gives the type of the column. `Mapped[str | None]` allows NULL; without `None`, the column is NOT NULL. `mapped_column` adds the details: primary key, size, uniqueness, default.

`CheckConstraint` writes a rule in the database itself. Pydantic validates what enters through the API; the constraint protects the table from every other path.

## Examples

A model for a shelf, and two routes that ask the database what was created:

The example is the file `inventory-service/steps/m05/examples/orm_models.py`:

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

Run the example in one terminal:

```bash
python -m uvicorn orm_models:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/columns
curl http://127.0.0.1:8000/constraints
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
[{"name":"id","type":"INTEGER","nullable":false},{"name":"code","type":"VARCHAR(10)","nullable":false},{"name":"capacity","type":"INTEGER","nullable":false},{"name":"note","type":"VARCHAR","nullable":true}]

200 application/json
{"primaryKey":["id"],"unique":[["code"]],"check":["capacity > 0"]}
```

The database confirms the model: only `note` accepts NULL, `code` is unique and the check on `capacity` exists in the table. `capacity` has a default of 50, but this default belongs to Python and does not appear in the table.

## Common errors

Changing the model and expecting the table to change: `create_all` creates missing tables and never alters an existing one, which is the job of the migrations. A class without a primary key: SQLAlchemy refuses it. Using the ORM model as the request body: keep Pydantic models for the API.

## Safety

Repeat the important rules in the database. A check in the code alone can be bypassed by a script, by another service or by two requests at the same time.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Create `models.py` with `Base` and `Product`: `id`, `sku` with size 7 and unique, `name` with size 80, and `quantity` with a check that refuses negative values. Create the tables in the lifespan with `Base.metadata.create_all(engine)`.

## Summary

One class per table, `Mapped` for types and NULL, and constraints for the rules that must always hold.

## Navigation

[Guide](../../../README.md) · [Previous: SQLite and SQLAlchemy 2.x](../sqlite-and-sqlalchemy/README.md) · [Next: One Session per Request](../session-per-request/README.md)
