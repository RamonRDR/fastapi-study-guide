from fastapi import HTTPException
from main import create_app, load_products
from pydantic import BaseModel

app = create_app()
products = load_products()


class CategoryProducts(BaseModel):
    category: str
    total: int
    skus: list[str]


@app.get("/categories/{category}/products")
def products_by_category(category: str) -> CategoryProducts:
    skus = sorted(product.sku for product in products if product.category == category)
    if not skus:
        raise HTTPException(404, "No product has this category.")
    return CategoryProducts(category=category, total=len(skus), skus=skus)
