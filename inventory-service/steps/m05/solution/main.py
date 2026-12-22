from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, Response
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import selectinload

from database import SessionDep
from models import Movement, Product
from schemas import SKU_PATTERN, NewMovement, NewProduct, ProductDetail, ProductOut

app = FastAPI(title="Inventory Service", version="0.0.6")
Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products", response_model=list[ProductOut])
def list_products(session: SessionDep, limit: Annotated[int, Query(ge=1, le=50)] = 10,
                  offset: Annotated[int, Query(ge=0)] = 0):
    return session.scalars(select(Product).order_by(Product.sku).limit(limit).offset(offset)).all()


@app.get("/products/{sku}", response_model=ProductDetail)
def read_product(sku: Sku, session: SessionDep):
    query = select(Product).where(Product.sku == sku).options(selectinload(Product.movements))
    product = session.scalar(query)
    if product is None:
        raise HTTPException(404, "Product not found.")
    return product


@app.post("/products", status_code=201, response_model=ProductOut)
def create_product(data: NewProduct, session: SessionDep):
    product = Product(**data.model_dump())
    session.add(product)
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(409, "This SKU already exists.") from error
    return product


@app.post("/products/{sku}/movements", status_code=201, response_model=ProductDetail)
def create_movement(sku: Sku, data: NewMovement, session: SessionDep):
    # The new quantity and the movement are saved together or not at all.
    try:
        with session.begin():
            product_id = session.scalar(update(Product).where(Product.sku == sku)
                                        .values(quantity=Product.quantity + data.change).returning(Product.id))
            if product_id is None:
                raise HTTPException(404, "Product not found.")
            session.add(Movement(product_id=product_id, change=data.change))
    except IntegrityError as error:
        raise HTTPException(409, "Not enough stock.") from error
    return read_product(sku, session)


@app.delete("/products/{sku}", status_code=204)
def delete_product(sku: Sku, session: SessionDep):
    try:
        with session.begin():
            if session.execute(delete(Product).where(Product.sku == sku)).rowcount == 0:
                raise HTTPException(404, "Product not found.")
    except IntegrityError as error:
        raise HTTPException(409, "This product has movements.") from error
    return Response(status_code=204)
