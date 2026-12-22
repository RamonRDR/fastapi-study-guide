# Middleware and Request Timing

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write middleware that measures request time and adds a request ID

## Prerequisites

[Streaming and Large Responses](../streaming-responses/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A middleware is code around every request. It runs before the route, calls `call_next` and receives the answer. It is the place for what all the routes need: an identifier, the time, headers.

The request ID connects everything that happened with one request. When a user reports an error, this number finds the lines of the log. Accept the ID that comes from another service, so that the same number follows the request in all of them, but only after validating it.

`time.perf_counter` measures durations. The header `Server-Timing` shows the time in the tools of the browser. The last middleware added is the outermost one.

## Examples

This middleware identifies, measures and records each request:

The example is the file `inventory-service/steps/m08/examples/request_id.py`:

```python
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
```

Run the example in one terminal:

```bash
python -m uvicorn request_id:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/stock -H "X-Request-ID: practice-0001"
curl -i http://127.0.0.1:8000/stock -H "X-Request-ID: bad id!"
curl -i http://127.0.0.1:8000/stock
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
x-request-id: practice-0001
{"CBL-001":120,"used_the_received_id":true}

200 application/json
{"CBL-001":120,"used_the_received_id":false}

200 application/json
{"CBL-001":120,"used_the_received_id":false}
```

The first ID was valid and came back equal. The second one has a space and a `!`, so the server created another. Without the header, it also created one. Your answers also have `server-timing`, and the server log has a line for each request.

## Common errors

Measuring with `time.time()`: the clock may be corrected in the middle; use `perf_counter`. Putting a rule of only some routes in the middleware: use a dependency. Reading the body there: large uploads go to memory. The time includes the route, not the sending of a long answer in parts.

## Safety

A header from the client is not trusted: without validation, a line break or a very long text would falsify the log. Do not record tokens, passwords, bodies or complete queries.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Write the middleware in `main.py`: validate the ID with the same rule, create one with `uuid4` when needed, return it in the answer and record method, path, status and time. Compare the times of the routes in the log: which is the slowest?

## Summary

One middleware gives every request an identity and a measured time.

## Navigation

[Guide](../../../README.md) · [Previous: Streaming and Large Responses](../streaming-responses/README.md) · [Next: Measuring Performance](../measuring-performance/README.md)
