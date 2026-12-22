from collections.abc import Iterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import CheckConstraint, ForeignKey, String, create_engine, event, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    __table_args__ = (CheckConstraint("quantity >= 0", name="quantity_not_negative"),)
    sku: Mapped[str] = mapped_column(String(7), primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    quantity: Mapped[int] = mapped_column(default=0)
    tags: Mapped[list["Tag"]] = relationship(cascade="all, delete-orphan", order_by="Tag.id")


class Tag(Base):
    __tablename__ = "tag"
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(ForeignKey("product.sku"))
    text: Mapped[str]


class NewProduct(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    name: str = Field(min_length=1, max_length=80)
    tags: list[str] = Field(default=[], max_length=5)


class ProductOut(NewProduct):
    model_config = ConfigDict(from_attributes=True)
    quantity: int

    @field_validator("tags", mode="before")
    @classmethod
    def tag_texts(cls, value):
        return [tag.text if isinstance(tag, Tag) else tag for tag in value]


class Movement(BaseModel):
    change: int = Field(ge=-10000, le=10000)


def enable_foreign_keys(connection, _):
    connection.execute("PRAGMA foreign_keys = ON")


def create_app(database_url: str) -> FastAPI:
    engine = create_engine(database_url)
    event.listen(engine, "connect", enable_foreign_keys)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        Base.metadata.create_all(engine)
        yield
        engine.dispose()

    app = FastAPI(title="Persistent catalog", lifespan=lifespan)

    def get_session() -> Iterator[Session]:
        with Session(engine) as session:
            yield session

    Database = Annotated[Session, Depends(get_session)]

    def find(session: Session, sku: str) -> Product:
        product = session.get(Product, sku)
        if product is None:
            raise HTTPException(404, "Product not found.")
        return product

    @app.post("/products", status_code=201)
    def create_product(data: NewProduct, session: Database) -> ProductOut:
        product = Product(sku=data.sku, name=data.name, tags=[Tag(text=text) for text in data.tags])
        session.add(product)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise HTTPException(409, "This SKU already exists.") from None
        return ProductOut.model_validate(product)

    @app.get("/products")
    def list_products(session: Database) -> list[ProductOut]:
        rows = session.scalars(select(Product).options(selectinload(Product.tags)).order_by(Product.sku))
        return [ProductOut.model_validate(product) for product in rows]

    @app.get("/products/{sku}")
    def read_product(sku: str, session: Database) -> ProductOut:
        return ProductOut.model_validate(find(session, sku))

    @app.post("/products/{sku}/movements")
    def move_stock(sku: str, movement: Movement, session: Database) -> ProductOut:
        find(session, sku)
        # The database calculates, so two requests at the same time do not lose a movement.
        change = update(Product).where(Product.sku == sku).values(quantity=Product.quantity + movement.change)
        try:
            session.execute(change)
            session.commit()
        except IntegrityError:
            session.rollback()
            raise HTTPException(409, "There is not enough stock.") from None
        return ProductOut.model_validate(find(session, sku))

    return app


app = create_app("sqlite:///inventory-project.db")
