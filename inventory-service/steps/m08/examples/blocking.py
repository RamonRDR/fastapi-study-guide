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
