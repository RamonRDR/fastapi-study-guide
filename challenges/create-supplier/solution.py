from fastapi import HTTPException, Response
from main import create_app
from pydantic import BaseModel, ConfigDict, Field

app = create_app()
suppliers = {}


class Supplier(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str = Field(pattern=r"^[A-Z]{3}$")
    name: str = Field(min_length=1, max_length=80)


@app.post("/suppliers", status_code=201)
def create_supplier(supplier: Supplier, response: Response) -> Supplier:
    if supplier.code in suppliers:
        raise HTTPException(409, "This supplier already exists.")
    suppliers[supplier.code] = supplier
    response.headers["Location"] = "/suppliers/" + supplier.code
    return supplier


@app.get("/suppliers/{code}")
def read_supplier(code: str) -> Supplier:
    if code not in suppliers:
        raise HTTPException(404, "No supplier has this code.")
    return suppliers[code]
