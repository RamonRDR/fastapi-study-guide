"""Alembic runs this file for every command."""
from logging.config import fileConfig

from alembic import context

from database import engine
from models import Base

fileConfig(context.config.config_file_name)

with engine.connect() as connection:
    # SQLite cannot change most columns in place, so batch mode copies the table.
    context.configure(connection=connection, target_metadata=Base.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
