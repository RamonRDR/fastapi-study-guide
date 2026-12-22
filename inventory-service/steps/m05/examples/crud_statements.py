from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field
from sqlalchemy import delete, insert, select, update
from sqlalchemy.orm import Mapped, mapped_column

from database import Base, SessionDep, practice_tables


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    quantity: Mapped[int]


class ProductData(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(ge=0)


app = FastAPI(title="CRUD", lifespan=practice_tables(lambda: [Product(name="USB-C cable 1 m", quantity=120)]))


@app.get("/products")
def list_products(session: SessionDep):
    rows = session.execute(select(Product.id, Product.name, Product.quantity).order_by(Product.id))
    return [dict(row) for row in rows.mappings()]


@app.post("/products", status_code=201)
def create_product(data: ProductData, session: SessionDep):
    product_id = session.scalar(insert(Product).values(**data.model_dump()).returning(Product.id))
    session.commit()
    return {"id": product_id, **data.model_dump()}


@app.put("/products/{product_id}")
def replace_product(product_id: int, data: ProductData, session: SessionDep):
    result = session.execute(update(Product).where(Product.id == product_id).values(**data.model_dump()))
    if result.rowcount == 0:
        raise HTTPException(404, "Product not found.")
    session.commit()
    return {"id": product_id, **data.model_dump()}


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, session: SessionDep):
    result = session.execute(delete(Product).where(Product.id == product_id))
    if result.rowcount == 0:
        raise HTTPException(404, "Product not found.")
    session.commit()
    return Response(status_code=204)
