from fastapi import FastAPI

from routers_app import products, warehouses

app = FastAPI(title="Routers")
app.include_router(products.router)
app.include_router(warehouses.router, prefix="/admin")
