"""Fixed tests of the project: they test your tests. Change test_reservations.py, not this file.

Your tests must pass with the correct application and fail with each error below.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
ERRORS = {
    "reserved units are ignored": ("service.py", "product.quantity - product.reserved", "product.quantity"),
    "the last unit cannot be reserved": ("service.py", "Product.reserved >= amount", "Product.reserved > amount"),
    "the reservation is not saved": ("service.py", "        self.session.commit()\n", ""),
    "a reservation made at the same time is lost": ("service.py", "values(reserved=Product.reserved + amount)",
                                                    "values(reserved=self.session.get(Product, sku).reserved + amount)"),
    "the warning is late": ("service.py", "if available <= 5", "if available < 5"),
    "the warning is never sent": ("service.py", "self.notifier.low_stock(sku, available)", "pass"),
    "zero units are accepted": ("main.py", "Field(ge=1, le=1000)", "Field(ge=0, le=1000)"),
    "the unknown product is a conflict": ("main.py", "HTTPException(404,", "HTTPException(409,"),
    "the conflict is a bad request": ("main.py", "HTTPException(409,", "HTTPException(400,"),
}


def run(folder):
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "test_reservations.py"],
                          cwd=folder, env=environment, capture_output=True, text=True, timeout=60)


@pytest.fixture
def copy(tmp_path):
    for name in ("main.py", "service.py", "test_reservations.py"):
        shutil.copy(HERE / name, tmp_path / name)
    return tmp_path


def test_your_tests_pass_and_do_not_open_the_real_database(copy):
    result = run(copy)
    assert result.returncode == 0, result.stdout
    assert not list(copy.glob("*.db"))


@pytest.mark.parametrize("error", ERRORS)
def test_your_tests_find(copy, error):
    name, right, wrong = ERRORS[error]
    source = (copy / name).read_text(encoding="utf-8")
    assert source.count(right) == 1, "main.py and service.py must not change"
    (copy / name).write_text(source.replace(right, wrong), encoding="utf-8")
    assert run(copy).returncode == 1, f"your tests did not notice that {error}"
