from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

old, new = FastAPI(version="1.0.0"), FastAPI(version="1.1.0")


class OldProduct(BaseModel):
    sku: str
    price: float


class NewProduct(BaseModel):
    sku: str
    price_cents: int
    currency: str = "BRL"


@old.get("/products", operation_id="list")
def old_list(limit: int = 20) -> list[OldProduct]: ...


@old.delete("/products", operation_id="clear")
def old_clear(): ...


@new.get("/products", operation_id="list")
def new_list(warehouse: str, limit: int = 20, offset: Annotated[int, Query()] = 0) -> list[NewProduct]: ...


@new.get("/warehouses", operation_id="warehouses")
def new_warehouses() -> list[str]: ...


def operations(document):
    return {f"{method.upper()} {path}": operation
            for path, methods in document["paths"].items() for method, operation in methods.items()}


def answer_fields(document, operation):
    schema = operation["responses"]["200"]["content"]["application/json"]["schema"]
    name = schema.get("items", schema).get("$ref", "").rpartition("/")[2]
    return set(document["components"]["schemas"][name]["properties"]) if name else set()


def review(before, after):
    """Return each change with True for compatible and False for breaking."""
    was, now = operations(before), operations(after)
    changes = [(f"{name}: operation removed", False) for name in was.keys() - now.keys()]
    changes += [(f"{name}: operation added", True) for name in now.keys() - was.keys()]
    for name in was.keys() & now.keys():
        old_parameters = {p["name"]: p["required"] for p in was[name].get("parameters", [])}
        new_parameters = {p["name"]: p["required"] for p in now[name].get("parameters", [])}
        changes += [(f"{name}: parameter {p} removed", False) for p in old_parameters.keys() - new_parameters.keys()]
        for parameter, required in new_parameters.items():
            if required and not old_parameters.get(parameter, False):
                changes.append((f"{name}: parameter {parameter} is now required", False))
            elif parameter not in old_parameters:
                changes.append((f"{name}: optional parameter {parameter} added", True))
        old_fields, new_fields = answer_fields(before, was[name]), answer_fields(after, now[name])
        changes += [(f"{name}: field {field} removed", False) for field in old_fields - new_fields]
        changes += [(f"{name}: field {field} added", True) for field in new_fields - old_fields]
    return sorted(changes)


app = FastAPI(title="Contract review")


@app.get("/review")
def show_review():
    changes = review(old.openapi(), new.openapi())
    return {"breaking": [text for text, compatible in changes if not compatible],
            "compatible": [text for text, compatible in changes if compatible]}
