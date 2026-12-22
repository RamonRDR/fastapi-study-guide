"""Business rules of the reservations. This file is correct: the project is to write its tests."""
from sqlalchemy import CheckConstraint, String, update
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "product"
    __table_args__ = (CheckConstraint("reserved <= quantity", name="reserved_fits"),)
    sku: Mapped[str] = mapped_column(String(7), primary_key=True)
    quantity: Mapped[int]
    reserved: Mapped[int] = mapped_column(default=0)


class ProductNotFound(Exception):
    pass


class NotEnoughStock(Exception):
    pass


class ReservationService:
    def __init__(self, session: Session, notifier):
        self.session = session
        self.notifier = notifier

    def available(self, sku: str) -> int:
        product = self.session.get(Product, sku)
        if product is None:
            raise ProductNotFound(sku)
        return product.quantity - product.reserved

    def reserve(self, sku: str, amount: int) -> int:
        """Reserve and return what is still available. Warn when 5 units or fewer are left."""
        self.available(sku)
        # The database checks and adds in one step, so two reservations at the same time are not lost.
        change = (update(Product).where(Product.sku == sku, Product.quantity - Product.reserved >= amount)
                  .values(reserved=Product.reserved + amount))
        if self.session.execute(change).rowcount == 0:
            self.session.rollback()
            raise NotEnoughStock(sku)
        self.session.commit()
        available = self.available(sku)
        if available <= 5:
            self.notifier.low_stock(sku, available)
        return available
