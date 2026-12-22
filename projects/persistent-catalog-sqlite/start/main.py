from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class NewProduct(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    name: str = Field(min_length=1, max_length=80)
    tags: list[str] = Field(default=[], max_length=5)


class ProductOut(NewProduct):
    quantity: int


class Movement(BaseModel):
    change: int = Field(ge=-10000, le=10000)


def create_app(database_url: str) -> FastAPI:
    """The tests call this function. Today it ignores the address, and a restart loses everything."""
    app = FastAPI(title="Persistent catalog")
    products: dict[str, dict] = {}

    def find(sku: str) -> dict:
        if sku not in products:
            raise HTTPException(404, "Product not found.")
        return products[sku]

    @app.post("/products", status_code=201)
    def create_product(data: NewProduct) -> ProductOut:
        if data.sku in products:
            raise HTTPException(409, "This SKU already exists.")
        products[data.sku] = {**data.model_dump(), "quantity": 0}
        return ProductOut(**products[data.sku])

    @app.get("/products")
    def list_products() -> list[ProductOut]:
        return [ProductOut(**product) for _, product in sorted(products.items())]

    @app.get("/products/{sku}")
    def read_product(sku: str) -> ProductOut:
        return ProductOut(**find(sku))

    @app.post("/products/{sku}/movements")
    def move_stock(sku: str, movement: Movement) -> ProductOut:
        product = find(sku)
        if product["quantity"] + movement.change < 0:
            raise HTTPException(409, "There is not enough stock.")
        product["quantity"] += movement.change
        return ProductOut(**product)

    return app


app = create_app("sqlite:///inventory-project.db")
