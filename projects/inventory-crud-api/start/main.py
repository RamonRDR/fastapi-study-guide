from fastapi import FastAPI

app = FastAPI(title="Inventory CRUD API")

# The tests empty this dictionary before each case. Keep its name: SKU -> product.
products: dict[str, dict] = {}


@app.get("/health")
def health():
    return {"status": "ok"}


# Create the endpoints of the project here.
