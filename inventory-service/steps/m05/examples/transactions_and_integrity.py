from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field
from sqlalchemy import CheckConstraint, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Stock(Base):
    __tablename__ = "stock"
    __table_args__ = (CheckConstraint("quantity >= 0", name="ck_stock_quantity"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    place: Mapped[str] = mapped_column(unique=True)
    quantity: Mapped[int]


class NewStock(BaseModel):
    place: str = Field(min_length=1, max_length=40)
    quantity: int = Field(ge=0)


app = FastAPI(title="Transactions", lifespan=practice_tables(lambda: [
    Stock(place="north", quantity=30), Stock(place="south", quantity=5),
]))


@app.get("/stock")
def read_stock(session: SessionDep):
    return {row.place: row.quantity for row in session.scalars(select(Stock).order_by(Stock.id))}


@app.post("/stock", status_code=201)
def create_stock(data: NewStock, session: SessionDep):
    session.add(Stock(**data.model_dump()))
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(409, "This place already exists.") from error
    return data


@app.post("/transfers", status_code=204)
def transfer(source: str, target: str, quantity: Annotated[int, Query(ge=1)], session: SessionDep):
    try:
        with session.begin():
            for place, change in ((target, quantity), (source, -quantity)):
                changed = session.execute(
                    update(Stock).where(Stock.place == place).values(quantity=Stock.quantity + change))
                if changed.rowcount == 0:
                    raise HTTPException(404, f"Unknown place: {place}.")
    except IntegrityError as error:
        raise HTTPException(409, "Not enough stock.") from error
    return Response(status_code=204)
