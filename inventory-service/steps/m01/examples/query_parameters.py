from fastapi import FastAPI

app = FastAPI(title="Query parameters")


@app.get("/products")
def list_products(category: str, limit: int = 10, in_stock: bool | None = None):
    return {"category": category, "limit": limit, "inStock": in_stock}
