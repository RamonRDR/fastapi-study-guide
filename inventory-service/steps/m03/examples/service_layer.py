from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query

app = FastAPI(title="Service layer")


class StockRepository:
    """Only stores and reads. No rules here."""

    def __init__(self):
        self.rows = {"CBL-001": 5}

    def get(self, sku: str) -> int | None:
        return self.rows.get(sku)

    def save(self, sku: str, quantity: int) -> None:
        self.rows[sku] = quantity


class NotEnoughStock(Exception):
    pass


class StockService:
    """Business rules. Knows nothing about HTTP."""

    def __init__(self, repository: StockRepository):
        self.repository = repository

    def take(self, sku: str, quantity: int) -> int:
        if quantity < 1:
            raise ValueError("The quantity must be positive.")
        current = self.repository.get(sku) or 0
        if quantity > current:
            raise NotEnoughStock(f"Only {current} left.")
        self.repository.save(sku, current - quantity)
        return current - quantity


repository = StockRepository()


def get_service() -> StockService:
    return StockService(repository)


@app.post("/stock/{sku}/take")
def take_stock(
    sku: str,
    quantity: Annotated[int, Query(ge=1)],
    service: Annotated[StockService, Depends(get_service)],
):
    try:
        return {"sku": sku, "left": service.take(sku, quantity)}
    except NotEnoughStock as error:
        raise HTTPException(409, str(error)) from error
