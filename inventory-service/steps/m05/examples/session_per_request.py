from fastapi import FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]


app = FastAPI(title="Session per request", lifespan=practice_tables(lambda: [
    Product(sku="CBL-001", name="USB-C cable 1 m"),
    Product(sku="LMP-001", name="Desk lamp"),
]))


@app.get("/products/{sku}")
def read_product(sku: str, session: SessionDep):
    product = session.scalar(select(Product).where(Product.sku == sku))
    if product is None:
        raise HTTPException(404, "Product not found.")
    return {"id": product.id, "sku": product.sku, "name": product.name}
