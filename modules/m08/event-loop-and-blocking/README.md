# The Event Loop and Blocking Calls

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Detect blocking calls and move them to a thread pool

## Prerequisites

[Sync or Async Path Operations](../sync-vs-async/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A call is blocking when it waits without giving control back. In the event loop, this stops the whole process: no other request advances, and not even `/health` answers.

There are three corrections. Change the route to `def`, and FastAPI uses a thread. Keep `async def` and pass the function to `run_in_threadpool`. Or use a library with `await`.

Threads solve waiting, not heavy calculation, because Python normally runs one calculation at a time in each process. Long calculations belong in another process.

## Examples

The example starts a small task that beats every 10 ms while the work of 300 ms happens. If the beats stop, the loop was blocked:

The example is the file `inventory-service/steps/m08/examples/blocking.py`:

```python
import asyncio
import time
from contextlib import suppress
from enum import Enum

from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool

app = FastAPI(title="Blocking calls")


class Mode(str, Enum):
    blocking = "blocking"
    thread_pool = "thread-pool"
    awaited = "awaited"


def old_library_call():
    time.sleep(0.3)  # A driver, a file or an HTTP client without async support.


async def heartbeat(beats: list[float]):
    while True:
        await asyncio.sleep(0.01)
        beats.append(time.perf_counter())


@app.get("/work/{mode}")
async def work(mode: Mode):
    beats: list[float] = []
    heart = asyncio.create_task(heartbeat(beats))
    await asyncio.sleep(0)
    if mode is Mode.blocking:
        old_library_call()
    elif mode is Mode.thread_pool:
        await run_in_threadpool(old_library_call)
    else:
        await asyncio.sleep(0.3)
    count = len(beats)
    heart.cancel()
    with suppress(asyncio.CancelledError):
        await heart
    return {"mode": mode, "loop_attended_others": count > 2}
```

Run the example in one terminal:

```bash
python -m uvicorn blocking:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/work/blocking
curl http://127.0.0.1:8000/work/thread-pool
curl http://127.0.0.1:8000/work/awaited
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"mode":"blocking","loop_attended_others":false}

200 application/json
{"mode":"thread-pool","loop_attended_others":true}

200 application/json
{"mode":"awaited","loop_attended_others":true}
```

With the direct call, the loop attended nobody. With the thread pool and with `await`, the same waiting time left the loop free.

## Common errors

Looking only at the time of the slow route: it is the same in the three cases; who suffers is everybody else. Blocking without noticing: reading a large file, DNS, `requests`, a password hash. Sending everything to the thread pool: with 40 slow calls, the next one waits in line.

## Safety

One blocked route is enough to stop the service, so a slow external service must have a timeout. In development, `PYTHONASYNCIODEBUG=1` makes the event loop warn about steps longer than 100 ms.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Restart the server. In one terminal, request the delivery days several times; in another, request the health at the same time:

```bash
curl http://127.0.0.1:8000/products/CBL-001/delivery-days
curl http://127.0.0.1:8000/health
```

Correct the route by changing it to `def`. Then try the other solution, with `run_in_threadpool`.

## Summary

What blocks does not go in the event loop: use `def`, a thread or `await`.

## Navigation

[Guide](../../../README.md) · [Previous: Sync or Async Path Operations](../sync-vs-async/README.md) · [Next: Background Tasks](../background-tasks/README.md)
