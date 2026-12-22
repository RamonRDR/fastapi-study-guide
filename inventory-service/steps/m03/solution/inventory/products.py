from fastapi import APIRouter, HTTPException, status

from inventory.dependencies import PageOptions, Service, Sku
from inventory.models import Product
from inventory.service import DuplicateSku, ProductNotFound

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products(page: PageOptions, service: Service) -> list[Product]:
    return service.list_page(page.limit, page.offset)


@router.get("/{sku}")
def read_product(sku: Sku, service: Service) -> Product:
    try:
        return service.get(sku)
    except ProductNotFound:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.") from None


@router.post("", status_code=status.HTTP_201_CREATED)
def create_product(product: Product, service: Service) -> Product:
    try:
        return service.create(product)
    except DuplicateSku:
        raise HTTPException(status.HTTP_409_CONFLICT, "This SKU already exists.") from None
