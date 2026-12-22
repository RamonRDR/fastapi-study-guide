from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse, RedirectResponse, StreamingResponse

app = FastAPI(title="Response classes")
MANUAL = Path(__file__).parent / "files" / "lamp-manual.txt"


@app.get("/label", response_class=PlainTextResponse)
def read_label():
    return "CBL-001 | USB-C cable 1 m"


@app.get("/panel", response_class=HTMLResponse)
def read_panel():
    return "<h1>Inventory</h1>"


@app.get("/manual")
def download_manual():
    return FileResponse(MANUAL, media_type="text/plain", filename="lamp-manual.txt")


def csv_rows():
    yield "sku,quantity\n"
    for sku, quantity in (("CBL-001", 120), ("LMP-001", 15)):
        yield f"{sku},{quantity}\n"


@app.get("/export")
def export_products():
    return StreamingResponse(csv_rows(), media_type="text/csv")


@app.get("/manuals/lamp")
def old_manual_address():
    return RedirectResponse("/manual", status_code=308)
