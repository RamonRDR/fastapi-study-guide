import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect
from stock_socket import app

client = TestClient(app)


def test_rest_needs_one_request_for_each_answer():
    assert client.get("/stock/CBL-001").json() == {"sku": "CBL-001", "quantity": 120}


def test_socket_keeps_the_conversation_open():
    with client.websocket_connect("/stock/CBL-001/changes") as socket:
        socket.send_json({"change": -2})
        assert socket.receive_json() == {"sku": "CBL-001", "quantity": 118}
        socket.send_json({"change": 5})
        assert socket.receive_json() == {"sku": "CBL-001", "quantity": 123}


def test_unknown_product_is_refused():
    with pytest.raises(WebSocketDisconnect) as closed, client.websocket_connect("/stock/XXX-999/changes"):
        pass
    assert closed.value.code == 1008


def test_sockets_are_not_in_openapi():
    assert list(app.openapi()["paths"]) == ["/stock/{sku}"]
