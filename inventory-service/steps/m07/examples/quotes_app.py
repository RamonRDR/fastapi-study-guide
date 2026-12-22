from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI(title="Quotes")


class SupplierUnavailable(Exception):
    pass


class SupplierClient:
    def cost_cents(self, sku: str) -> int:
        raise SupplierUnavailable("The real supplier is not available in this practice.")


def get_supplier() -> SupplierClient:
    return SupplierClient()


def get_today() -> date:
    return date.today()


@app.get("/quotes/{sku}")
def quote(sku: str, supplier: Annotated[SupplierClient, Depends(get_supplier)],
          today: Annotated[date, Depends(get_today)]):
    try:
        cost = supplier.cost_cents(sku)
    except SupplierUnavailable:
        raise HTTPException(503, "The supplier is not available.") from None
    return {"sku": sku, "cost_cents": cost, "date": today}
