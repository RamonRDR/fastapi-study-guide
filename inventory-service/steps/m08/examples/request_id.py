import logging
import re
import time
from uuid import uuid4

from fastapi import FastAPI, Request

app = FastAPI(title="Request ID")
logger = logging.getLogger("uvicorn.error")
VALID_ID = re.compile(r"[A-Za-z0-9-]{8,64}")


@app.middleware("http")
async def identify_and_measure(request: Request, call_next):
    received = request.headers.get("X-Request-ID", "")
    request.state.request_id = received if VALID_ID.fullmatch(received) else uuid4().hex
    start = time.perf_counter()
    response = await call_next(request)
    milliseconds = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request.state.request_id
    response.headers["Server-Timing"] = f"app;dur={milliseconds:.1f}"
    logger.info("%s %s %s %d %.1f ms", request.state.request_id, request.method, request.url.path,
                response.status_code, milliseconds)
    return response


@app.get("/stock")
def read_stock(request: Request):
    return {"CBL-001": 120, "used_the_received_id": request.state.request_id == request.headers.get("X-Request-ID")}
