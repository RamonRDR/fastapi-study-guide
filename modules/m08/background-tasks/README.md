# Background Tasks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run short work after the response with BackgroundTasks and know its limits

## Prerequisites

[The Event Loop and Blocking Calls](../event-loop-and-blocking/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Some work does not need to delay the answer, such as sending a message. `BackgroundTasks` runs a function after the answer is sent, in the same process.

The honest status is 202: the request was accepted, but the work is not finished. If the client needs the result, give it a place to look.

The limits are important. If the process stops, the task is lost. Nobody tries again. The task uses the same machine as the requests. It is good for short work whose loss is acceptable; the rest needs a queue, the subject of the last lesson.

## Examples

The example confirms an order. Order 13 simulates a failure of the message service:

The example is the file `inventory-service/steps/m08/examples/background.py`:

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

Run the example in one terminal:

```bash
python -m uvicorn background:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i -X POST http://127.0.0.1:8000/orders/7/confirmation
curl http://127.0.0.1:8000/orders/7/confirmation
curl -X POST http://127.0.0.1:8000/orders/13/confirmation
curl http://127.0.0.1:8000/orders/13/confirmation
curl -i http://127.0.0.1:8000/orders/8/confirmation
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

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

The first answer said `pending`, and the next request already found `sent`. For order 13, the client received the same 202, and only the second request and the server log show the failure.

## Common errors

Raising `HTTPException` in the task: the answer has already gone. Letting the exception escape: the client knows nothing; record the failure. Using the session of the request: open a new one inside the task. Using `async def` with a call that blocks: the rule of the previous lesson applies here too.

## Safety

Do not promise in the answer something that may not happen. For money, orders and legal obligations, save the work in the database before answering.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

POST /products/{sku}/alerts takes one second, because it waits for the message service. Move the sending to a background task, answer 202 and record `failed` when the sending fails. Measure the time of the answer before and after.

## Summary

Short work after the answer, with 202, a record of the failure, and without guarantees.

## Navigation

[Guide](../../../README.md) · [Previous: The Event Loop and Blocking Calls](../event-loop-and-blocking/README.md) · [Next: Streaming and Large Responses](../streaming-responses/README.md)
