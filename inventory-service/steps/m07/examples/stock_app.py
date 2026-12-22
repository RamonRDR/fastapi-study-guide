from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path
from sqlalchemy import CheckConstraint, create_engine, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

app = FastAPI(title="Stock")
engine = create_engine("sqlite:///practice.db")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    __table_args__ = (CheckConstraint("quantity >= 0", name="quantity_not_negative"),)
    sku: Mapped[str] = mapped_column(primary_key=True)
    quantity: Mapped[int]


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session


Database = Annotated[Session, Depends(get_session)]


@app.get("/products")
def list_products(session: Database):
    return [{"sku": p.sku, "quantity": p.quantity} for p in session.scalars(select(Product).order_by(Product.sku))]


@app.post("/products/{sku}/exits/{quantity}")
def take(sku: str, quantity: Annotated[int, Path(ge=1)], session: Database):
    product = session.get(Product, sku)
    if product is None:
        raise HTTPException(404, "Product not found.")
    product.quantity -= quantity
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "There is not enough stock.") from None
    return {"sku": sku, "quantity": product.quantity}
