"""Fixed tests of the project. Change models.py and the migrations, not this file."""
import os
import subprocess
import sys
from pathlib import Path

import pytest
from sqlalchemy import create_engine, inspect, text

CONFIGURATION = Path(__file__).with_name("migrations") / "alembic.ini"
OLD_ROWS = [("CBL-001", "USB-C cable 1 m", "Fictional Cables"), ("CBL-002", "HDMI cable 2 m", " Fictional Cables "),
            ("LMP-001", "Desk lamp", "Fictional Lights"), ("MSE-001", "Wireless mouse", None),
            ("KBD-001", "Keyboard", "  ")]
SUPPLIERS = """SELECT product.sku, supplier.name FROM product
               LEFT JOIN supplier ON supplier.id = product.supplier_id ORDER BY product.sku"""
EXPECTED = [("CBL-001", "Fictional Cables"), ("CBL-002", "Fictional Cables"), ("KBD-001", None),
            ("LMP-001", "Fictional Lights"), ("MSE-001", None)]


class Database:
    def __init__(self, path):
        self.url = f"sqlite:///{path.as_posix()}"

    def alembic(self, *arguments):
        environment = dict(os.environ, INVENTORY_DATABASE_URL=self.url, PYTHONDONTWRITEBYTECODE="1")
        result = subprocess.run([sys.executable, "-m", "alembic", "-c", str(CONFIGURATION), *arguments],
                                env=environment, capture_output=True, text=True, timeout=60)
        assert result.returncode == 0, result.stdout + result.stderr

    def query(self, statement):
        engine = create_engine(self.url)
        try:
            with engine.connect() as connection:
                return [tuple(row) for row in connection.execute(text(statement))]
        finally:
            engine.dispose()

    def insert_old(self, rows):
        engine = create_engine(self.url)
        with engine.begin() as connection:
            for sku, name, supplier in rows:
                connection.execute(text("INSERT INTO product (sku, name, supplier_name) VALUES (:sku, :name, :supplier)"),
                                   {"sku": sku, "name": name, "supplier": supplier})
        engine.dispose()

    def change_old(self, sku, supplier):
        engine = create_engine(self.url)
        with engine.begin() as connection:
            connection.execute(text("UPDATE product SET supplier_name = :supplier WHERE sku = :sku"),
                               {"sku": sku, "supplier": supplier})
        engine.dispose()

    def columns(self, table):
        engine = create_engine(self.url)
        try:
            return {column["name"] for column in inspect(engine).get_columns(table)}
        finally:
            engine.dispose()


@pytest.fixture
def database(tmp_path):
    database = Database(tmp_path / "project.db")
    database.alembic("upgrade", "0001")
    database.insert_old(OLD_ROWS)
    return database


def test_0002_expands_without_removing(database):
    database.alembic("upgrade", "0002")
    assert database.columns("product") == {"sku", "name", "supplier_name", "supplier_id"}
    assert database.query(SUPPLIERS) == EXPECTED


def test_equal_suppliers_become_one(database):
    database.alembic("upgrade", "head")
    assert database.query("SELECT name FROM supplier ORDER BY name") == [("Fictional Cables",), ("Fictional Lights",)]


def test_0003_contracts_and_keeps_the_data(database):
    database.alembic("upgrade", "head")
    assert database.columns("product") == {"sku", "name", "supplier_id"}
    assert database.query(SUPPLIERS) == EXPECTED


def test_rows_written_between_the_migrations_are_not_lost(database):
    database.alembic("upgrade", "0002")
    database.insert_old([("DSK-001", "Desk", "Fictional Desks"), ("DSK-002", "Small desk", "Fictional Lights")])
    database.alembic("upgrade", "head")
    rows = dict(database.query(SUPPLIERS))
    assert (rows["DSK-001"], rows["DSK-002"]) == ("Fictional Desks", "Fictional Lights")


def test_changes_made_between_the_migrations_are_not_lost(database):
    database.alembic("upgrade", "0002")
    database.change_old("CBL-001", "Fictional Desks")
    database.change_old("LMP-001", None)
    database.change_old("MSE-001", "Fictional Lights")
    database.alembic("upgrade", "head")
    rows = dict(database.query(SUPPLIERS))
    assert (rows["CBL-001"], rows["LMP-001"], rows["MSE-001"]) == ("Fictional Desks", None, "Fictional Lights")


def test_downgrade_from_0002_keeps_the_text(database):
    database.alembic("upgrade", "0002")
    database.change_old("CBL-001", "Fictional Desks")
    database.alembic("downgrade", "0001")
    assert database.columns("product") == {"sku", "name", "supplier_name"}
    names = dict(database.query("SELECT sku, supplier_name FROM product"))
    assert (names["CBL-001"], names["LMP-001"]) == ("Fictional Desks", "Fictional Lights")


def test_downgrade_gives_the_text_back(database):
    database.alembic("upgrade", "head")
    database.alembic("downgrade", "0001")
    assert database.columns("product") == {"sku", "name", "supplier_name"}
    names = dict(database.query("SELECT sku, supplier_name FROM product"))
    assert (names["CBL-002"], names["MSE-001"]) == ("Fictional Cables", None)


def test_empty_database_and_models_agree(tmp_path):
    database = Database(tmp_path / "empty.db")
    database.alembic("upgrade", "head")
    database.alembic("check")
    assert "supplier_id" in database.columns("product")
