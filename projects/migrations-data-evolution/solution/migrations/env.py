"""Alembic runs this file for every command."""
import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine

from models import Base

fileConfig(context.config.config_file_name)
engine = create_engine(os.environ.get("INVENTORY_DATABASE_URL", "sqlite:///inventory-migrations.db"))

with engine.connect() as connection:
    # SQLite cannot change most columns in place, so batch mode copies the table.
    context.configure(connection=connection, target_metadata=Base.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
