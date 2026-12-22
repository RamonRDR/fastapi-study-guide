import os
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

engine = create_engine(os.environ.get("PRACTICE_DATABASE_URL", "sqlite:///migrations.db"))
app = FastAPI(title="Data evolution")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    price: Mapped[float]
    price_cents: Mapped[int | None]


class NewProduct(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    price_cents: int = Field(ge=0)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def show(product: Product) -> dict:
    # Rows written by the previous version of the service may still have no price_cents.
    cents = product.price_cents if product.price_cents is not None else round(product.price * 100)
    return {"id": product.id, "name": product.name, "price": cents / 100, "price_cents": cents}


@app.get("/products")
def list_products(session: SessionDep):
    return [show(product) for product in session.scalars(select(Product).order_by(Product.id))]


@app.post("/products", status_code=201)
def create_product(data: NewProduct, session: SessionDep):
    # Write both columns until no client and no other server reads the old one.
    product = Product(name=data.name, price=data.price_cents / 100, price_cents=data.price_cents)
    session.add(product)
    session.commit()
    return show(product)
