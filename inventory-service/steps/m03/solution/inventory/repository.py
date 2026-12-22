from inventory.models import Product


class ProductRepository:
    def __init__(self, products: list[Product]):
        self.rows = {product.sku: product for product in products}

    @classmethod
    def with_sample_data(cls):
        return cls([Product(sku="CBL-001", name="USB-C cable 1 m", quantity=120),
                    Product(sku="LMP-001", name="Desk lamp", quantity=15)])

    def list_page(self, limit: int, offset: int) -> list[Product]:
        return list(self.rows.values())[offset:offset + limit]

    def get(self, sku: str) -> Product | None:
        return self.rows.get(sku)

    def add(self, product: Product) -> None:
        self.rows[product.sku] = product

    def clear(self) -> None:
        self.rows.clear()
