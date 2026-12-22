# Tareas en segundo plano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar trabajos cortos después de la respuesta con BackgroundTasks y conocer sus límites

## Prerrequisitos

[El event loop y las llamadas bloqueantes](../event-loop-and-blocking/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Algunos trabajos no necesitan retrasar la respuesta, como enviar un mensaje. `BackgroundTasks` ejecuta una función después de enviar la respuesta, en el mismo proceso.

El estado honesto es 202: la solicitud se aceptó, pero el trabajo no ha terminado. Si el cliente necesita el resultado, dale un lugar donde consultarlo.

Los límites son importantes. Si el proceso se detiene, la tarea se pierde. Nadie lo intenta de nuevo. La tarea usa la misma máquina que las solicitudes. Sirve para trabajo corto cuya pérdida es aceptable; el resto necesita una cola, tema de la última lección.

## Ejemplos

El ejemplo confirma un pedido. El pedido 13 simula un fallo del servicio de mensajes:

El ejemplo es el archivo `inventory-service/steps/m08/examples/background.py`:

```python
import logging
from typing import Annotated

from fastapi import BackgroundTasks, FastAPI, HTTPException, Path

app = FastAPI(title="Background tasks")
logger = logging.getLogger("uvicorn.error")
messages: dict[int, str] = {}


async def send_message(order_id: int):
    # A fictional sender. It writes the result, because nobody waits for it.
    try:
        if order_id == 13:
            raise ConnectionError("The message service refused the connection.")
        messages[order_id] = "sent"
    except ConnectionError:
        logger.exception("message for order %d failed", order_id)
        messages[order_id] = "failed"


@app.post("/orders/{order_id}/confirmation", status_code=202)
def confirm(order_id: Annotated[int, Path(ge=1, le=100)], tasks: BackgroundTasks):
    messages[order_id] = "pending"
    tasks.add_task(send_message, order_id)
    return {"order_id": order_id, "message": messages[order_id]}


@app.get("/orders/{order_id}/confirmation")
def read_confirmation(order_id: int):
    if order_id not in messages:
        raise HTTPException(404, "There is no message for this order.")
    return {"order_id": order_id, "message": messages[order_id]}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn background:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i -X POST http://127.0.0.1:8000/orders/7/confirmation
curl http://127.0.0.1:8000/orders/7/confirmation
curl -X POST http://127.0.0.1:8000/orders/13/confirmation
curl http://127.0.0.1:8000/orders/13/confirmation
curl -i http://127.0.0.1:8000/orders/8/confirmation
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
202 application/json
{"order_id":7,"message":"pending"}

200 application/json
{"order_id":7,"message":"sent"}

202 application/json
{"order_id":13,"message":"pending"}

200 application/json
{"order_id":13,"message":"failed"}

404 application/json
{"detail":"There is no message for this order."}
```

La primera respuesta dijo `pending`, y la solicitud siguiente ya encontró `sent`. En el pedido 13, el cliente recibió el mismo 202, y solo la segunda solicitud y el log del servidor muestran el fallo.

## Errores comunes

Lanzar `HTTPException` en la tarea: la respuesta ya se envió. Dejar escapar la excepción: el cliente no se entera; registra el fallo. Usar la sesión de la solicitud: abre una nueva dentro de la tarea. Usar `async def` con una llamada que bloquea: la regla de la lección anterior también vale aquí.

## Seguridad

No prometas en la respuesta algo que puede no ocurrir. Para dinero, pedidos y obligaciones legales, guarda el trabajo en la base de datos antes de responder.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m08/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

POST /products/{sku}/alerts tarda un segundo, porque espera al servicio de mensajes. Mueve el envío a una tarea en segundo plano, responde 202 y registra `failed` cuando el envío falle. Mide el tiempo de la respuesta antes y después.

## Resumen

Trabajo corto después de la respuesta, con 202, registro del fallo y sin garantías.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El event loop y las llamadas bloqueantes](../event-loop-and-blocking/README.es.md) · [Siguiente: Streaming y respuestas grandes](../streaming-responses/README.es.md)
