import os
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Response
from sqlalchemy import ForeignKey, create_engine, event, func, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, joinedload, mapped_column, relationship

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///practice.db"))


class Base(DeclarativeBase):
    pass


class Supplier(Base):
    __tablename__ = "m08_supplier"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Product(Base):
    __tablename__ = "m08_product"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    supplier_id: Mapped[int] = mapped_column(ForeignKey("m08_supplier.id"))
    supplier: Mapped[Supplier] = relationship()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if not session.scalar(select(func.count()).select_from(Product)):
            session.add_all(Product(name=f"Product {n}", supplier=Supplier(name=f"Supplier {n}")) for n in range(1, 21))
            session.commit()
    yield


app = FastAPI(title="Slow queries", lifespan=lifespan)


@event.listens_for(engine, "before_cursor_execute")
def count_query(connection, *_):
    connection.info["queries"] = connection.info.get("queries", 0) + 1


def get_session():
    with Session(engine) as session:
        info = session.connection().info
        info["queries"] = 0
        yield session


Database = Annotated[Session, Depends(get_session)]


def answer(products, session: Session, response: Response):
    names = [product.supplier.name for product in products]
    response.headers["X-Query-Count"] = str(session.connection().info["queries"])
    return {"products": len(names)}


@app.get("/slow")
def slow(session: Database, response: Response):
    return answer(session.scalars(select(Product)).all(), session, response)


@app.get("/fast")
def fast(session: Database, response: Response):
    return answer(session.scalars(select(Product).options(joinedload(Product.supplier))).all(), session, response)


@app.get("/query-plan")
def query_plan(session: Database):
    plan = "EXPLAIN QUERY PLAN SELECT * FROM m08_product WHERE "
    return {"by_name": session.execute(text(plan + "name = 'Product 7'")).first().detail,
            "by_id": session.execute(text(plan + "id = 7")).first().detail}
