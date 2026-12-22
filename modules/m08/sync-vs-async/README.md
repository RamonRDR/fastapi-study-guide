# Sync or Async Path Operations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between def and async def and explain how FastAPI runs each one

## Prerequisites

[Contract and Regression Tests](../../m07/contract-regression-tests/README.md), with the environment active and the terminal in the repository folder.

## Concepts

FastAPI attends many requests at the same time in one process. The event loop does the coordination: it runs one piece of code at a time and changes to another request when it finds an `await`.

A route with `def` runs in a thread pool. It may wait with normal code, such as SQLAlchemy without async, because only its thread stops. The pool has 40 threads by default. A route with `async def` runs in the event loop, so everything slow inside it needs `await`.

The rule is short. If the library offers `await`, use `async def`. If the library is normal, use `def`. If you do not know, use `def`. The same rule applies to dependencies, and the two kinds may be mixed.

## Examples

Each route says where it ran:

The example is the file `inventory-service/steps/m08/examples/sync_or_async.py`:

```python
import asyncio
import time
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI(title="Sync or async")


def where() -> str:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return "thread pool"
    return "event loop"


def sync_dependency() -> str:
    return where()


@app.get("/sync")
def sync_route():
    time.sleep(0.05)  # Waiting here is fine: only this thread stops.
    return {"route": where()}


@app.get("/async")
async def async_route():
    await asyncio.sleep(0.05)  # "await" lets the loop attend other requests.
    return {"route": where()}


@app.get("/mixed")
async def mixed_route(dependency: Annotated[str, Depends(sync_dependency)]):
    return {"route": where(), "dependency": dependency}
```

Run the example in one terminal:

```bash
python -m uvicorn sync_or_async:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/sync
curl http://127.0.0.1:8000/async
curl http://127.0.0.1:8000/mixed
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"route":"thread pool"}

200 application/json
{"route":"event loop"}

200 application/json
{"route":"event loop","dependency":"thread pool"}
```

The `def` route ran in a thread and the `async def` one in the event loop. In the last one, the route is async, but its dependency with `def` went to the thread pool.

## Common errors

Thinking that `async def` is always faster: it helps when there is waiting, not when there is calculation. Calling a function with `async def` without `await`: it does not run, and Python only gives a warning. Using `time.sleep` or a normal database driver inside `async def`: all the requests stop.

## Safety

Threads run at the same time, so two requests may change the same variable. Protect the shared data with a lock, or leave it in the database.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Read `main.py` and write, for each route, where it runs and what it waits for. One route uses `async def` with a call that does not have `await`. Find it: the next lesson corrects it.

## Summary

`def` for normal libraries, `async def` only when what is slow has `await`.

## Navigation

[Guide](../../../README.md) · [Next: The Event Loop and Blocking Calls](../event-loop-and-blocking/README.md)
