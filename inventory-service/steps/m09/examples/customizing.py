from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.routing import APIRoute


def operation_id(route: APIRoute) -> str:
    return route.name  # Generated clients use this name for their functions.


app = FastAPI(
    title="Inventory API",
    version="2.1.0",
    summary="Stock of a fictional store.",
    license_info={"name": "MIT", "identifier": "MIT"},
    servers=[{"url": "http://127.0.0.1:8000", "description": "Local practice"}],
    generate_unique_id_function=operation_id,
)


@app.get("/stock")
def read_stock() -> dict[str, int]:
    return {"CBL-001": 120}


def custom_openapi():
    if not app.openapi_schema:
        document = get_openapi(title=app.title, version=app.version, summary=app.summary, routes=app.routes,
                               license_info=app.license_info, servers=app.servers)
        document["info"]["x-audience"] = "internal"
        app.openapi_schema = document
    return app.openapi_schema


app.openapi = custom_openapi
