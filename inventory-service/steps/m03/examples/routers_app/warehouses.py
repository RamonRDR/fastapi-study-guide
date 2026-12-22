from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException


def require_practice_header(x_practice: Annotated[str | None, Header()] = None):
    if x_practice != "yes":
        raise HTTPException(400, "Send the X-Practice header with the value yes.")


router = APIRouter(prefix="/warehouses", tags=["warehouses"], dependencies=[Depends(require_practice_header)])


@router.get("")
def list_warehouses():
    return [{"id": 1, "city": "Recife"}]
