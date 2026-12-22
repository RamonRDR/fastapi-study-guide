"""Your tests. Cover the service and the routes, with an isolated database and a fake notifier."""
from main import app


def test_the_application_has_a_title():
    assert app.title == "Reservations"
