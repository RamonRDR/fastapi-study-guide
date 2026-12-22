"""Fixtures that pytest gives to every test file of this folder."""
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient
from main import SECRET_KEY, Base, Product, app, get_session
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool


@pytest.fixture
def engine():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine):
    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    # Without "with", the lifespan does not run, so the real database is never opened.
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def make_product(engine):
    def make(**changes):
        values = {"sku": "CBL-001", "name": "USB-C cable 1 m", "quantity": 5} | changes
        with Session(engine) as session:
            session.add(Product(**values))
            session.commit()
        return values

    return make


@pytest.fixture
def bearer():
    def make(username, minutes=5):
        claims = {"sub": username, "exp": datetime.now(timezone.utc) + timedelta(minutes=minutes)}
        return {"Authorization": "Bearer " + jwt.encode(claims, SECRET_KEY, algorithm="HS256")}

    return make
