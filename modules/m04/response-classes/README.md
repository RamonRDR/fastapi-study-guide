# Response Classes and Media Types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Return JSON, plain text, files and streams with the right response class

## Prerequisites

[A Consistent Error Contract](../error-contract/README.md), with the environment active and the terminal in the repository folder.

## Concepts

JSON is only the default. A response class defines the media type and how the content is sent: `PlainTextResponse`, `HTMLResponse`, `FileResponse`, `StreamingResponse` and `RedirectResponse`.

With `response_class` in the decorator, you return the content and the documentation shows the right type. When you return the response object itself, FastAPI sends it as it is, without `response_model`.

`FileResponse` sends a file in parts, without loading it whole. `StreamingResponse` sends what a generator produces, piece by piece, which is good for a long export.

## Examples

A text, a page, a file, a CSV produced line by line and a redirect:

The example is the file `inventory-service/steps/m04/examples/response_classes.py`:

```python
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
```

Run the example in one terminal:

```bash
python -m uvicorn response_classes:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/label
curl -i http://127.0.0.1:8000/panel
curl -i http://127.0.0.1:8000/manual
curl -i http://127.0.0.1:8000/export
curl -i http://127.0.0.1:8000/manuals/lamp
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 text/plain
CBL-001 | USB-C cable 1 m

200 text/html
<h1>Inventory</h1>

200 text/plain
content-disposition: attachment; filename="lamp-manual.txt"
Desk lamp LMP-001
Use a bulb of up to 10 W.

200 text/csv
sku,quantity
CBL-001,120
LMP-001,15

308
location: /manual
```

Each answer has its own media type. `content-disposition` asks the browser to download the file with that name. The 308 has no body: `location` says where the resource is now.

## Common errors

Returning a dictionary in a route with `PlainTextResponse`: the server answers 500, because it expected text. An error in the middle of a stream: the status 200 has already been sent, so check what you can before starting. A relative file path: it depends on the folder from which the server was started, so build it from `__file__`.

## Safety

Never build a file path with a value from the client; use an identifier and look for the path in your own list. When you put data into HTML, escape it, because a name could contain a script.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Add GET /products/{sku}/label, which answers text/plain with the SKU and the name, separated by a vertical bar. Keep the 404 for unknown products.

## Summary

Choose the class according to the content, and remember that a returned response object leaves as it is.

## Navigation

[Guide](../../../README.md) · [Previous: A Consistent Error Contract](../error-contract/README.md) · [Next: Response Headers and Location](../response-headers/README.md)
