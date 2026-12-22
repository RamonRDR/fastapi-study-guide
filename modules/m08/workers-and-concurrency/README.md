# Workers, Concurrency and Limits

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain uvicorn workers and concurrency limits and when a task queue is needed

## Prerequisites

[Measuring Performance](../measuring-performance/README.md), with the environment active and the terminal in the repository folder.

## Concepts

One uvicorn process uses about one CPU core for Python. With `--workers 4`, uvicorn starts four processes that share the same port. Each one has its own memory, its own event loop and its own database connections.

So nothing important may live in a global variable: a counter, a session or a cache would have a different value in each process. Use the database or a service such as Redis.

Every resource has a limit. When it is full, refusing quickly with 503 is better than letting everybody wait. `--limit-concurrency` does this for the whole process, and a semaphore does it for one expensive route.

A task queue, such as Celery, Dramatiq or RQ, is needed when the work is long, needs new attempts, must survive a restart or uses a lot of CPU. The route saves the work and answers 202, and other processes do it.

## Examples

The example has a counter in memory and a report that accepts two at a time. The simulation asks for five reports together:

The example is the file `inventory-service/steps/m08/examples/workers.py`:

```python
import asyncio
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="Workers and concurrency")
visits = 0
report_slots = asyncio.Semaphore(2)


@app.get("/visits")
async def count_visit():
    global visits
    visits += 1  # Each worker process has its own number.
    return {"visits_in_this_process": visits}


@app.get("/report")
async def report():
    if report_slots.locked():
        raise HTTPException(503, "Too many reports now.", headers={"Retry-After": "5"})
    async with report_slots:
        await asyncio.sleep(0.05)
        return {"report": "ready"}


@app.get("/simulation")
async def simulate(jobs: Annotated[int, Query(ge=1, le=20)] = 5):
    async def one():
        try:
            return (await report())["report"]
        except HTTPException as error:
            return str(error.status_code)

    results = await asyncio.gather(*(one() for _ in range(jobs)))
    return {"ready": results.count("ready"), "refused": results.count("503")}
```

Run the example in one terminal:

```bash
python -m uvicorn workers:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/visits
curl http://127.0.0.1:8000/visits
curl http://127.0.0.1:8000/report
curl http://127.0.0.1:8000/simulation?jobs=5
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"visits_in_this_process":1}

200 application/json
{"visits_in_this_process":2}

200 application/json
{"report":"ready"}

200 application/json
{"ready":2,"refused":3}
```

With one process, the counter goes from 1 to 2. In the simulation, two reports were ready and three were refused immediately. If you add `--workers 2` to the command and repeat `/visits`, the numbers mix, because there are two counters.

## Common errors

Using `--workers` with `--reload`: they do not work together. More workers than the machine supports: the memory ends and the CPU changes from one to another all the time; start with the number of cores and measure. 4 workers with 15 connections each: the database receives up to 60.

## Safety

The limits in memory of module M06 also count per process. With 4 workers, a limit of 5 attempts may allow 20.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

Look for global variables in `main.py` and decide which ones would fail with two workers. Then add `--workers 2` to your command, create an alert and read it several times: sometimes it is not found. Write where this data should live.

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl -i http://127.0.0.1:8000/products -H "X-Request-ID: practice-0001"
curl -i http://127.0.0.1:8000/products.csv
curl http://127.0.0.1:8000/products/CBL-001/delivery-days
curl -i -X POST http://127.0.0.1:8000/products/LMP-001/alerts
curl http://127.0.0.1:8000/products/LMP-001/alerts
curl -i -X POST http://127.0.0.1:8000/products/XXX-999/alerts
```

The responses, in order:

```text
200 application/json
x-request-id: practice-0001
x-query-count: 1
[{"sku":"CBL-001","name":"USB-C cable 1 m","supplier":"Fictional Cables"},{"sku":"LMP-001","name":"Desk lamp","supplier":"Fictional Lights"},{"sku":"MSE-001","name":"Wireless mouse","supplier":"Fictional Devices"}]

200 text/csv
transfer-encoding: chunked
sku,quantity
CBL-001,120
LMP-001,25
MSE-001,60

200 application/json
{"sku":"CBL-001","days":7}

202 application/json
{"sku":"LMP-001","alert":"pending"}

200 application/json
{"sku":"LMP-001","alert":"sent"}

404 application/json
{"detail":"Product not found."}
```

## Summary

Processes do not share memory; limit what is expensive, and send long work to a queue.

## Navigation

[Guide](../../../README.md) · [Previous: Measuring Performance](../measuring-performance/README.md)
