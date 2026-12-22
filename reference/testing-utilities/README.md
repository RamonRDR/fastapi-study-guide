# Testing Utilities

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Testing Utilities category by purpose, signature, example and the lesson that teaches it

## How to use this page

Each entry has its purpose, a signature with the most useful options, an example and the lesson that teaches it. The examples are complete: copy one to a file and run it. When nothing is printed, every `assert` is true. A function whose name starts with `test_` runs with `python -m pytest`.

## TestClient

Calls the application without a server. It works in normal functions, also for async routes.

Signature:

```text
TestClient(app, base_url=..., raise_server_exceptions=..., headers=...)
```

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}


response = TestClient(app).get("/health")
assert (response.status_code, response.json()) == (200, {"status": "ok"})
```

Lesson: [Testing with TestClient](../../modules/m07/test-client/README.md)

## dependency_overrides

Replaces a dependency in the tests. The key is the original function. Clean the dictionary after each test.

Signature:

```text
app.dependency_overrides[original] = replacement
```

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def get_user():
    return "real user"


@app.get("/me")
def me(user: Annotated[str, Depends(get_user)]):
    return user


client = TestClient(app)
app.dependency_overrides[get_user] = lambda: "test user"
assert client.get("/me").json() == "test user"
app.dependency_overrides.clear()
assert client.get("/me").json() == "real user"
```

Lesson: [Dependency Overrides](../../modules/m07/dependency-overrides/README.md)

## raise_server_exceptions

By default, an unexpected error appears in the test. With `False`, the test sees the 500 that the client would receive.

Signature:

```text
TestClient(app, raise_server_exceptions=...)
```

```python
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/fail")
def fail():
    raise RuntimeError("broken")


with pytest.raises(RuntimeError):
    TestClient(app).get("/fail")
assert TestClient(app, raise_server_exceptions=False).get("/fail").status_code == 500
```

Lesson: [Testing with TestClient](../../modules/m07/test-client/README.md)

## pytest.fixture

Prepares what a test needs and gives it by the name of the parameter. The code after `yield` cleans up.

Signature:

```text
@pytest.fixture
```

```python
import pytest


@pytest.fixture
def stock():
    data = {"CBL-001": 5}
    yield data
    data.clear()


def test_stock(stock):
    assert stock["CBL-001"] == 5
```

Lesson: [Fixtures, Factories and Fictional Data](../../modules/m07/fixtures-and-factories/README.md)

## pytest.mark.parametrize

Runs the same test with several values. Each value appears as a separate test in the result.

Signature:

```text
@pytest.mark.parametrize(names, values)
```

```python
import pytest


@pytest.mark.parametrize(("quantity", "valid"), [(0, False), (1, True), (1000, True)])
def test_quantity(quantity, valid):
    assert (0 < quantity <= 1000) == valid
```

Lesson: [Fixtures, Factories and Fictional Data](../../modules/m07/fixtures-and-factories/README.md)

## pytest.raises

Checks that the code raises an exception. The test fails when nothing is raised.

Signature:

```text
raises(expected_exception, match=...)
```

```python
import pytest


def reserve(available, amount):
    if amount > available:
        raise ValueError("not enough stock")


with pytest.raises(ValueError, match="stock"):
    reserve(available=2, amount=3)
```

Only in this reference. Related lesson: [A Testing Strategy for APIs](../../modules/m07/testing-strategy/README.md)

## In-memory database

Creates a database only for the test. StaticPool keeps one connection, because each new one would have an empty database.

Signature:

```text
create_engine("sqlite://", poolclass=StaticPool)
```

```python
from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool

engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE product (sku TEXT)"))
with engine.connect() as connection:
    assert connection.execute(text("SELECT count(*) FROM product")).scalar() == 0
engine.dispose()
```

Lesson: [Testing with an Isolated Database](../../modules/m07/database-tests/README.md)

## monkeypatch

Changes an environment variable or an attribute during one test, and undoes it at the end.

Signature:

```text
monkeypatch.setenv(name, value)
```

```python
import os


def test_page_size(monkeypatch):
    monkeypatch.setenv("INVENTORY_PAGE_SIZE", "50")
    assert os.environ["INVENTORY_PAGE_SIZE"] == "50"
```

Only in this reference. Related lesson: [Fixtures, Factories and Fictional Data](../../modules/m07/fixtures-and-factories/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Middleware](../middleware/README.md) · [Next: SQLAlchemy Patterns](../sqlalchemy-patterns/README.md)
