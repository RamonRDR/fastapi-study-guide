from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import ForeignKey, select
from sqlalchemy.orm import Mapped, joinedload, mapped_column, relationship

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]
    supplier_cost_cents: Mapped[int]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"))
    category: Mapped[Category] = relationship()


class FromOrm(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class CategoryOut(FromOrm):
    name: str


class ProductOut(FromOrm):
    sku: str
    name: str
    category: CategoryOut


app = FastAPI(title="ORM to response models", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m", supplier_cost_cents=430, category=Category(name="cables")),
    Product(sku="LMP-001", name="Desk lamp", supplier_cost_cents=3100, category=Category(name="lighting")),
]))


@app.get("/products", response_model=list[ProductOut])
def list_products(session: SessionDep):
    return session.scalars(select(Product).options(joinedload(Product.category)).order_by(Product.id)).all()


@app.get("/products/{sku}/label")
def read_label(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return ProductOut.model_validate(product).model_dump(include={"sku", "name"})
