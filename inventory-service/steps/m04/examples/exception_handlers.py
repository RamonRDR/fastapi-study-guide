from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Exception handlers")


class InventoryError(Exception):
    status_code = 400


class ProductNotFound(InventoryError):
    status_code = 404


class NotEnoughStock(InventoryError):
    status_code = 409


@app.exception_handler(InventoryError)
async def inventory_error(request: Request, exc: InventoryError):
    return JSONResponse({"error": type(exc).__name__, "message": str(exc)}, status_code=exc.status_code)


def take(sku: str, quantity: int) -> int:
    if quantity < 1:
        raise InventoryError("The quantity must be positive.")
    stock = {"CBL-001": 5}
    if sku not in stock:
        raise ProductNotFound(f"No product has the SKU {sku}.")
    if quantity > stock[sku]:
        raise NotEnoughStock(f"Only {stock[sku]} left.")
    return stock[sku] - quantity


@app.post("/products/{sku}/take")
def take_product(sku: str, quantity: int):
    return {"left": take(sku, quantity)}
