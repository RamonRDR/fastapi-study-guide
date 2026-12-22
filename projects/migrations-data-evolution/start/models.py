from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    sku: Mapped[str] = mapped_column(String(7), primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    supplier_name: Mapped[str | None] = mapped_column(String(80))


# Move the supplier to its own table, with the migrations 0002 and 0003.
