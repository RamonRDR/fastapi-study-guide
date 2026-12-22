import pytest
from fastapi.testclient import TestClient
from main import app, get_notifier, get_session
from service import Base, NotEnoughStock, Product, ProductNotFound, ReservationService
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool


class FakeNotifier:
    def __init__(self):
        self.warnings = []

    def low_stock(self, sku, available):
        self.warnings.append((sku, available))


@pytest.fixture
def engine():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Product(sku="CBL-001", quantity=20, reserved=4))
        session.commit()
    yield engine
    engine.dispose()


@pytest.fixture
def notifier():
    return FakeNotifier()


@pytest.fixture
def service(engine, notifier):
    with Session(engine) as session:
        yield ReservationService(session, notifier)


@pytest.fixture
def client(engine, notifier):
    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    app.dependency_overrides[get_notifier] = lambda: notifier
    yield TestClient(app)
    app.dependency_overrides.clear()


def reserved(engine):
    with Session(engine) as session:
        return session.get(Product, "CBL-001").reserved


def test_available_discounts_the_reserved(service):
    assert service.available("CBL-001") == 16


def test_reservation_is_saved(service, engine):
    assert service.reserve("CBL-001", 3) == 13
    assert reserved(engine) == 7


def test_everything_can_be_reserved(service):
    assert service.reserve("CBL-001", 16) == 0


def test_more_than_available_is_refused(service, engine):
    with pytest.raises(NotEnoughStock):
        service.reserve("CBL-001", 17)
    assert reserved(engine) == 4


def test_reservations_at_the_same_time_are_not_lost(service, engine, notifier):
    old = service.session.get(Product, "CBL-001")  # Without this variable, the session forgets what it read.
    with Session(engine) as other:
        ReservationService(other, notifier).reserve("CBL-001", 2)
    assert old.reserved == 4
    assert service.reserve("CBL-001", 3) == 11
    assert reserved(engine) == 9


def test_unknown_product(service):
    with pytest.raises(ProductNotFound):
        service.available("XXX-999")


@pytest.mark.parametrize(("amount", "warnings"), [(10, []), (11, [("CBL-001", 5)])])
def test_warning_starts_with_five_units(service, notifier, amount, warnings):
    service.reserve("CBL-001", amount)
    assert notifier.warnings == warnings


def test_route_reserves(client, engine):
    response = client.post("/products/CBL-001/reservations", json={"amount": 2})
    assert (response.status_code, response.json()) == (201, {"sku": "CBL-001", "available": 14})
    assert reserved(engine) == 6


@pytest.mark.parametrize(("sku", "amount", "expected"), [("CBL-001", 17, 409), ("XXX-999", 1, 404), ("CBL-001", 0, 422)])
def test_route_refuses(client, engine, sku, amount, expected):
    assert client.post(f"/products/{sku}/reservations", json={"amount": amount}).status_code == expected
    assert reserved(engine) == 4
