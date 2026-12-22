# GraphQL y WebSockets en resumen

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar REST con GraphQL y WebSockets y reconocer cuándo encaja cada uno

## Prerrequisitos

[Deprecación y sunset](../deprecation/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

REST tiene muchas direcciones, y el servidor decide el formato de cada respuesta. Funciona con las cachés, los estados y las herramientas de HTTP. Es el mejor comienzo para la mayoría de las APIs.

GraphQL tiene una dirección, y el cliente escribe qué campos quiere. Encaja cuando muchas pantallas distintas necesitan partes distintas de datos relacionados. El costo: la caché por dirección no funciona, una consulta puede ser muy pesada, y el permiso debe comprobarse en cada campo. Una consulta es así:

```text
query {
  product(sku: "CBL-001") {
    name
    quantity
  }
}
```

Un WebSocket es una conexión que permanece abierta, y los dos lados envían mensajes en cualquier momento. Encaja con conversaciones, juegos y paneles en vivo. El costo: las conexiones ocupan el servidor, y debes tratar la reconexión. Si solo envía el servidor, los server-sent events son más simples.

## Ejemplos

FastAPI tiene WebSockets, y `TestClient` puede hablar con ellos:

El ejemplo es el archivo `inventory-service/steps/m09/examples/test_stock_socket.py`:

```python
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
```

`inventory-service/steps/m09/examples/stock_socket.py`:

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, WebSocketException, status

app = FastAPI(title="Stock by WebSocket")
stock = {"CBL-001": 120}


@app.get("/stock/{sku}")
def read_stock(sku: str):
    return {"sku": sku, "quantity": stock.get(sku, 0)}


@app.websocket("/stock/{sku}/changes")
async def follow_stock(socket: WebSocket, sku: str):
    if sku not in stock:
        raise WebSocketException(status.WS_1008_POLICY_VIOLATION, "Unknown product.")
    await socket.accept()
    try:
        while True:
            change = await socket.receive_json()
            stock[sku] += int(change["change"])
            await socket.send_json({"sku": sku, "quantity": stock[sku]})
    except WebSocketDisconnect:
        pass  # The client closed the connection.
```

Ejecuta estos comandos en este orden. Cada uno va seguido de su salida:

```bash
python -m pytest -q inventory-service/steps/m09/examples/test_stock_socket.py
```

```text
.... [100%]
4 passed
```

## Resultados esperados

Con REST, cada pregunta tuvo una respuesta. En el socket, dos mensajes usaron la misma conexión. El producto desconocido se rechazó con el código 1008. La última prueba muestra que OpenAPI no describe WebSockets: documenta los mensajes en otro lugar.

## Errores comunes

Elegir GraphQL porque es moderno: empieza por las necesidades del cliente. Usar un WebSocket para preguntar algo una vez: basta un GET. Guardar la lista de conexiones en memoria con varios workers: cada proceso conoce solo las suyas.

## Seguridad

CORS no protege los WebSockets: comprueba el header `Origin` y la identidad antes de `accept`. En GraphQL, limita la profundidad y el costo de las consultas. Esta guía no instala una biblioteca de GraphQL, y el uvicorn de este lock necesita el paquete `websockets` para servir WebSockets fuera de las pruebas.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m09/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Para cada caso, escribe si usarías REST, GraphQL, un WebSocket o server-sent events, y por qué: un catálogo público, un chat entre empleados, un panel que muestra el stock en vivo, una aplicación con diez pantallas distintas de los mismos datos. Después compara tu servicio con la referencia de abajo.

Para comparar con la referencia, detén tu servidor y ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/solution --host 127.0.0.1 --port 8000
```

Envía estas solicitudes:

```bash
curl -i http://127.0.0.1:8000/products/CBL-001
curl http://127.0.0.1:8000/v2/products/CBL-001
curl -i http://127.0.0.1:8000/v2/products/XXX-999
curl http://127.0.0.1:8000/contract-summary
```

Las respuestas, en orden:

```text
200 application/json
deprecation: @1896048000
sunset: Wed, 31 Jul 2030 00:00:00 GMT
link: </v2/products>; rel="successor-version"
{"sku":"CBL-001","name":"USB-C cable 1 m","price":12.9}

200 application/json
{"sku":"CBL-001","name":"USB-C cable 1 m","price_cents":1290}

404 application/json
{"detail":"Product not found."}

200 application/json
{"GET /health":"health","GET /products":"list_products_v1 (deprecated)","GET /products/{sku}":"read_product_v1 (deprecated)","GET /v2/products":"list_products","GET /v2/products/{sku}":"read_product"}
```

## Resumen

REST por defecto, GraphQL para lecturas muy distintas, WebSocket para conversaciones en ambos sentidos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Deprecación y sunset](../deprecation/README.es.md)
