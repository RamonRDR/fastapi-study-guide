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
