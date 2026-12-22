# SQLite and SQLAlchemy 2.x

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Connect to a local SQLite database through a SQLAlchemy 2.x engine

## Prerequisites

[Empty and Conditional Responses](../../m04/conditional-responses/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Until now the data disappeared when the server stopped. A database keeps it. SQLite is a complete database in a single file, comes with Python and needs no server, which is ideal for study.

SQLAlchemy is the library that talks to the database. Its starting point is the engine: it knows the address and keeps a pool of connections. The address `sqlite:///practice.db` means a file in the folder where you run the server. The file is opened only on the first use.

`engine.begin()` opens a transaction and saves it at the end; `engine.connect()` is enough for reading. In `text`, values enter through names with a colon, such as `:minimum`.

## Examples

The example creates a table at startup, puts two rows in it and reads them with SQL:

The example is the file `inventory-service/steps/m05/examples/sqlite_and_sqlalchemy.py`:

```python
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import create_engine, text

DATABASE_URL = os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db")
engine = create_engine(DATABASE_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.begin() as connection:
        connection.execute(text("DROP TABLE IF EXISTS stock"))
        connection.execute(text("CREATE TABLE stock (sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL)"))
        connection.execute(
            text("INSERT INTO stock (sku, quantity) VALUES (:sku, :quantity)"),
            [{"sku": "CBL-001", "quantity": 120}, {"sku": "LMP-001", "quantity": 15}],
        )
    yield
    engine.dispose()


app = FastAPI(title="SQLite and SQLAlchemy", lifespan=lifespan)


@app.get("/database")
def read_database():
    with engine.connect() as connection:
        total = connection.scalar(text("SELECT count(*) FROM stock"))
    return {"dialect": engine.dialect.name, "driver": engine.dialect.driver, "rows": total}


@app.get("/stock")
def read_stock(minimum: int = 0):
    query = text("SELECT sku, quantity FROM stock WHERE quantity >= :minimum ORDER BY sku")
    with engine.connect() as connection:
        rows = connection.execute(query, {"minimum": minimum}).mappings().all()
    return [dict(row) for row in rows]
```

Run the example in one terminal:

```bash
python -m uvicorn sqlite_and_sqlalchemy:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/database
curl http://127.0.0.1:8000/stock
curl "http://127.0.0.1:8000/stock?minimum=100"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"dialect":"sqlite","driver":"pysqlite","rows":2}

200 application/json
[{"sku":"CBL-001","quantity":120},{"sku":"LMP-001","quantity":15}]

200 application/json
[{"sku":"CBL-001","quantity":120}]
```

The two rows came from the file. Each start of this example deletes and creates the table again, so that you always see the same result. The file `practice.db` remains in the repository folder, and Git ignores it.

## Common errors

An f-string to build SQL: use parameters. A change that disappears: it was made with `connect()` without a commit. A new empty database that nobody expected: the address is relative, so the server was started from another folder. Database is locked: another program is writing to the same file.

## Safety

Parameters are the protection against SQL injection: the value travels separately and never becomes SQL. The variable `PRACTICE_DATABASE_URL` can change the address, but these examples delete their tables, so never point it at data you want to keep.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Check that the application answers:

```bash
curl http://127.0.0.1:8000/health
```

Create `database.py` with an engine whose address comes from `INVENTORY_DATABASE_URL` and is `sqlite:///inventory.db` by default. Add a route GET /database that runs `SELECT 1` and returns the result.

## Summary

The engine knows the address and keeps the connections, and values always travel as parameters.

## Navigation

[Guide](../../../README.md) · [Next: Declarative ORM Models](../orm-models/README.md)
