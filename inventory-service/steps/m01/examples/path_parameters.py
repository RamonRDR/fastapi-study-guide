from enum import Enum

from fastapi import FastAPI

app = FastAPI(title="Path parameters")


class Category(str, Enum):
    cables = "cables"
    lighting = "lighting"


@app.get("/products/{product_id}")
def read_product(product_id: int):
    return {"productId": product_id, "next": product_id + 1}


@app.get("/categories/{category}")
def read_category(category: Category):
    return {"category": category, "isLighting": category is Category.lighting}


@app.get("/files/{file_path:path}")
def read_file_name(file_path: str):
    return {"filePath": file_path}
