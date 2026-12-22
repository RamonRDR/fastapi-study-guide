# Transactions, Constraints and Integrity Errors

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Commit and roll back transactions and turn integrity errors into 409 responses

## Prerequisites

[Relationships and Loading Strategies](../relationships/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A transaction joins several changes: either all are saved or none is. `session.commit()` confirms and `session.rollback()` undoes. `with session.begin()` does it for you: it confirms at the end and undoes if an exception passes through.

When a change breaks a constraint, SQLAlchemy raises `IntegrityError`. For the client, that is usually a 409: the request is well formed, but it conflicts with the data.

Let the database decide. Asking first whether the name exists and inserting afterwards leaves a gap in which another request can insert the same name.

## Examples

Creating a place and transferring units between two places:

The example is the file `inventory-service/steps/m05/examples/transactions_and_integrity.py`:

```python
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
```

The request body is in the file `inventory-service/steps/m05/requests/place.json`:

```json
{
  "place": "north",
  "quantity": 8
}
```

Run the example in one terminal:

```bash
python -m uvicorn transactions_and_integrity:app --app-dir inventory-service/steps/m05/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i -X POST http://127.0.0.1:8000/stock -H "Content-Type: application/json" -d "@inventory-service/steps/m05/requests/place.json"
curl -i -X POST "http://127.0.0.1:8000/transfers?source=north&target=south&quantity=10"
curl http://127.0.0.1:8000/stock
curl -i -X POST "http://127.0.0.1:8000/transfers?source=north&target=south&quantity=500"
curl -i -X POST "http://127.0.0.1:8000/transfers?source=west&target=south&quantity=1"
curl http://127.0.0.1:8000/stock
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
409 application/json
{"detail":"This place already exists."}

204

200 application/json
{"north":20,"south":15}

409 application/json
{"detail":"Not enough stock."}

404 application/json
{"detail":"Unknown place: west."}

200 application/json
{"north":20,"south":15}
```

The transfer of 500 had already added units to south when the check on north failed. The transaction undid both changes, and so did the 404 for an unknown place: the last reading is the same as before the two errors.

## Common errors

A `commit` after each step: an error in the middle leaves half of the operation saved. Using the session after an `IntegrityError` without `rollback`: it refuses to continue. Reading the quantity, subtracting in Python and saving: two requests can read the same value, so let the UPDATE calculate, as in `Stock.quantity + change`.

## Safety

The message of `IntegrityError` contains the SQL and the values. Record it in the server log if you need it, and send the client your own text. Since other constraints can also fail, choose the message only when you know which one it can be.

## Guided activity

Work in the file `inventory-service/steps/m05/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m05/start --host 127.0.0.1 --port 8000
```

Create POST /products/{sku}/movements, which changes the quantity and saves the movement in one transaction. Answer 409 for insufficient stock, for a repeated SKU and for deleting a product that has movements.

## Summary

Group what must happen together, let constraints decide and turn `IntegrityError` into 409.

## Navigation

[Guide](../../../README.md) · [Previous: Relationships and Loading Strategies](../relationships/README.md) · [Next: From ORM Objects to Response Models](../orm-to-response-models/README.md)
