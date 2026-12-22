from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Reorder")


class ReorderOut(BaseModel):
    quantity_to_order: int


def quantity_to_order(quantity: int, minimum: int, pack_size: int) -> int:
    """Whole packs needed to reach the minimum again."""
    missing = max(minimum - quantity, 0)
    return -(-missing // pack_size) * pack_size


@app.get("/reorder")
def reorder(quantity: Annotated[int, Query(ge=0)], minimum: Annotated[int, Query(ge=0)],
            pack_size: Annotated[int, Query(ge=1)] = 10) -> ReorderOut:
    return ReorderOut(quantity_to_order=quantity_to_order(quantity, minimum, pack_size))
