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
