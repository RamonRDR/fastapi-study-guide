from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products():
    return ["CBL-001", "LMP-001"]


@router.get("/{sku}")
def read_product(sku: str):
    return {"sku": sku}
