from typing import Literal

from fastapi import FastAPI
from sqlalchemy import ForeignKey, event, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship, selectinload

from database import Base, SessionDep, practice_tables


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    products: Mapped[list["Product"]] = relationship(back_populates="category", order_by="Product.id")


class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"), index=True)
    category: Mapped[Category] = relationship(back_populates="products")


app = FastAPI(title="Relationships", lifespan=practice_tables(lambda: [
    Category(name="cables", products=[Product(name="USB-C cable 1 m"), Product(name="HDMI cable 2 m")]),
    Category(name="lighting", products=[Product(name="Desk lamp")]),
    Category(name="tools", products=[]),
]))


@event.listens_for(Session, "do_orm_execute")
def count_queries(state):
    state.session.info["queries"] = state.session.info.get("queries", 0) + 1


@app.get("/categories")
def list_categories(session: SessionDep, loading: Literal["lazy", "selectin"] = "lazy"):
    query = select(Category).order_by(Category.id)
    if loading == "selectin":
        query = query.options(selectinload(Category.products))
    categories = {c.name: [p.name for p in c.products] for c in session.scalars(query)}
    return {"queries": session.info["queries"], "categories": categories}
