from inventory.models import Product
from inventory.repository import ProductRepository


class ProductNotFound(Exception):
    pass


class DuplicateSku(Exception):
    pass


class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def list_page(self, limit: int, offset: int) -> list[Product]:
        return self.repository.list_page(limit, offset)

    def get(self, sku: str) -> Product:
        product = self.repository.get(sku)
        if product is None:
            raise ProductNotFound
        return product

    def create(self, product: Product) -> Product:
        if self.repository.get(product.sku):
            raise DuplicateSku
        self.repository.add(product)
        return product
