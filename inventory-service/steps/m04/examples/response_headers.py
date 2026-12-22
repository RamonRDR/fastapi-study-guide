from fastapi import FastAPI, HTTPException, Response, status

app = FastAPI(title="Response headers")
products = {1: "USB-C cable 1 m"}


@app.get("/products/{product_id}")
def read_product(product_id: int, response: Response):
    if product_id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    response.headers["Cache-Control"] = "private, max-age=60"
    return {"id": product_id, "name": products[product_id]}


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(name: str, response: Response):
    product_id = max(products) + 1
    products[product_id] = name
    response.headers["Location"] = app.url_path_for("read_product", product_id=product_id)
    return {"id": product_id, "name": name}


@app.get("/theme")
def choose_theme(response: Response):
    response.set_cookie("theme", "dark", max_age=3600, httponly=True, samesite="lax")
    return {"theme": "dark"}
