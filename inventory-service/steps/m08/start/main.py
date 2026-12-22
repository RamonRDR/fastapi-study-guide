import os
import time
from collections.abc import Iterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from sqlalchemy import ForeignKey, create_engine, event, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship

engine = create_engine(os.environ.get("INVENTORY_DATABASE_URL", "sqlite:///inventory-m08.db"))
alerts: dict[str, str] = {}


class Base(DeclarativeBase):
    pass


class Supplier(Base):
    __tablename__ = "supplier"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    quantity: Mapped[int]
    supplier_id: Mapped[int] = mapped_column(ForeignKey("supplier.id"))
    supplier: Mapped[Supplier] = relationship()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if session.get(Product, "CBL-001") is None:
            for sku, name, quantity, supplier in (("CBL-001", "USB-C cable 1 m", 120, "Fictional Cables"),
                                                  ("LMP-001", "Desk lamp", 25, "Fictional Lights"),
                                                  ("MSE-001", "Wireless mouse", 60, "Fictional Devices")):
                session.add(Product(sku=sku, name=name, quantity=quantity, supplier=Supplier(name=supplier)))
            session.commit()
    yield


app = FastAPI(title="Inventory Service", version="0.0.9", lifespan=lifespan)


@event.listens_for(engine, "before_cursor_execute")
def count_query(connection, *_):
    connection.info["queries"] = connection.info.get("queries", 0) + 1


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        session.connection().info["queries"] = 0
        yield session


Database = Annotated[Session, Depends(get_session)]


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/products")
def list_products(session: Database, response: Response):
    products = session.scalars(select(Product).order_by(Product.sku)).all()
    answer = [{"sku": p.sku, "name": p.name, "supplier": p.supplier.name} for p in products]
    response.headers["X-Query-Count"] = str(session.connection().info["queries"])
    return answer


@app.get("/products.csv")
def export_products(session: Database):
    lines = ["sku,quantity"] + [f"{p.sku},{p.quantity}" for p in session.scalars(select(Product).order_by(Product.sku))]
    return Response("\r\n".join(lines) + "\r\n", media_type="text/csv")


def ask_supplier(sku: str) -> int:
    time.sleep(0.3)  # The fictional supplier library has no async support.
    return 7


@app.get("/products/{sku}/delivery-days")
async def delivery_days(sku: str):
    return {"sku": sku, "days": ask_supplier(sku)}


def send_alert(sku: str):
    time.sleep(1)  # A fictional and slow message service.
    alerts[sku] = "sent"


@app.post("/products/{sku}/alerts")
def create_alert(sku: str, session: Database):
    if session.get(Product, sku) is None:
        raise HTTPException(404, "Product not found.")
    send_alert(sku)
    return {"sku": sku, "alert": alerts[sku]}


@app.get("/products/{sku}/alerts")
def read_alert(sku: str):
    if sku not in alerts:
        raise HTTPException(404, "There is no alert for this product.")
    return {"sku": sku, "alert": alerts[sku]}


# The answers are correct, but the application waits in the wrong places. The M08 lessons correct them.
