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
