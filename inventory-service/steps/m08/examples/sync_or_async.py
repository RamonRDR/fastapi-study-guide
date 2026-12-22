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
