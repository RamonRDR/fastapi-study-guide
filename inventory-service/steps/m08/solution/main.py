import csv
import io
import logging
import os
import re
import time
from collections.abc import Iterator
from contextlib import asynccontextmanager
from typing import Annotated
from uuid import uuid4

from fastapi import BackgroundTasks, Depends, FastAPI, HTTPException, Request, Response
from fastapi.responses import StreamingResponse
from sqlalchemy import ForeignKey, create_engine, event, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, joinedload, mapped_column, relationship

engine = create_engine(os.environ.get("INVENTORY_DATABASE_URL", "sqlite:///inventory-m08.db"))
logger = logging.getLogger("uvicorn.error")
VALID_ID = re.compile(r"[A-Za-z0-9-]{8,64}")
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


app = FastAPI(title="Inventory Service", version="0.0.10", lifespan=lifespan)


@app.middleware("http")
async def identify_and_measure(request: Request, call_next):
    received = request.headers.get("X-Request-ID", "")
    request_id = received if VALID_ID.fullmatch(received) else uuid4().hex
    start = time.perf_counter()
    response = await call_next(request)
    milliseconds = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request_id
    logger.info("%s %s %s %d %.1f ms", request_id, request.method, request.url.path, response.status_code, milliseconds)
    return response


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
    products = session.scalars(select(Product).options(joinedload(Product.supplier)).order_by(Product.sku)).all()
    answer = [{"sku": p.sku, "name": p.name, "supplier": p.supplier.name} for p in products]
    response.headers["X-Query-Count"] = str(session.connection().info["queries"])
    return answer


def csv_lines() -> Iterator[str]:
    # The session lives inside the generator, because the response is sent after the route returns.
    with Session(engine) as session:
        yield "sku,quantity\r\n"
        for product in session.scalars(select(Product).order_by(Product.sku).execution_options(yield_per=100)):
            buffer = io.StringIO()
            csv.writer(buffer).writerow([product.sku, product.quantity])
            yield buffer.getvalue()


@app.get("/products.csv")
def export_products():
    return StreamingResponse(csv_lines(), media_type="text/csv")


def ask_supplier(sku: str) -> int:
    time.sleep(0.3)  # The fictional supplier library has no async support.
    return 7


@app.get("/products/{sku}/delivery-days")
def delivery_days(sku: str):
    return {"sku": sku, "days": ask_supplier(sku)}


async def send_alert(sku: str):
    try:
        alerts[sku] = "sent"
    except Exception:
        logger.exception("alert for %s failed", sku)
        alerts[sku] = "failed"


@app.post("/products/{sku}/alerts", status_code=202)
def create_alert(sku: str, session: Database, tasks: BackgroundTasks):
    if session.get(Product, sku) is None:
        raise HTTPException(404, "Product not found.")
    alerts[sku] = "pending"
    tasks.add_task(send_alert, sku)
    return {"sku": sku, "alert": alerts[sku]}


@app.get("/products/{sku}/alerts")
def read_alert(sku: str):
    if sku not in alerts:
        raise HTTPException(404, "There is no alert for this product.")
    return {"sku": sku, "alert": alerts[sku]}
