"""The routes of the reservations. This file is correct: the project is to write its tests."""
import logging
from collections.abc import Iterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
from service import Base, NotEnoughStock, ProductNotFound, ReservationService
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///inventory-reservations.db")


class LogNotifier:
    def low_stock(self, sku: str, available: int) -> None:
        logging.getLogger("uvicorn.error").warning("low stock: %s has %d", sku, available)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Reservations", lifespan=lifespan)


class Reservation(BaseModel):
    amount: int = Field(ge=1, le=1000)


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session


def get_notifier() -> LogNotifier:
    return LogNotifier()


def get_service(session: Annotated[Session, Depends(get_session)],
                notifier: Annotated[LogNotifier, Depends(get_notifier)]) -> ReservationService:
    return ReservationService(session, notifier)


@app.post("/products/{sku}/reservations", status_code=201)
def reserve(sku: str, data: Reservation, service: Annotated[ReservationService, Depends(get_service)]):
    try:
        return {"sku": sku, "available": service.reserve(sku, data.amount)}
    except ProductNotFound:
        raise HTTPException(404, "Product not found.") from None
    except NotEnoughStock:
        raise HTTPException(409, "There is not enough stock.") from None
