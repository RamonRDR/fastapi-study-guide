from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Request body")


class StockEntry(BaseModel):
    sku: str
    quantity: int
    note: str | None = None


@app.post("/warehouses/{warehouse_id}/entries")
def add_entry(warehouse_id: int, entry: StockEntry, dry_run: bool = False):
    return {"warehouseId": warehouse_id, "dryRun": dry_run, "entry": entry, "boxes": entry.quantity // 10}
