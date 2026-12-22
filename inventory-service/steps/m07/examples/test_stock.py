import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from stock_app import Base, Product, app, get_session


@pytest.fixture
def engine():
    # A new database in memory for each test. StaticPool keeps its only connection open.
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Product(sku="CBL-001", quantity=5))
        session.commit()
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine):
    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_exit_is_saved(client, engine):
    assert client.post("/products/CBL-001/exits/2").json() == {"sku": "CBL-001", "quantity": 3}
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 3


def test_each_test_starts_with_the_same_data(client):
    assert client.get("/products").json() == [{"sku": "CBL-001", "quantity": 5}]


def test_refused_exit_changes_nothing(client, engine):
    response = client.post("/products/CBL-001/exits/6")
    assert (response.status_code, response.json()) == (409, {"detail": "There is not enough stock."})
    with Session(engine) as session:
        assert session.get(Product, "CBL-001").quantity == 5


def test_negative_exit_is_not_an_entry(client):
    assert client.post("/products/CBL-001/exits/-2").status_code == 422
    assert client.get("/products").json() == [{"sku": "CBL-001", "quantity": 5}]
