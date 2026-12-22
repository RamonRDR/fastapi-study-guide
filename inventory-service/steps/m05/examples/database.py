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
