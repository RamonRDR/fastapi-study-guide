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
