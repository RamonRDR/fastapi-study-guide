# Auto-reload, Logs and Debugging

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use auto-reload during development and read server logs to find a failing request

## Prerequisites

[Project Layout and the Inventory Service](../project-layout/README.md), and your health route in the M00 start folder.

## Concepts

With --reload, Uvicorn watches Python files and restarts the application when one changes. The option --reload-dir limits the watch to one folder, so it does not scan the virtual environment.

The access log has one line per request: client, method, path and status. A 4xx status means that the server refused the request; a 5xx status means that the server failed while handling it.

When your code raises an unexpected exception, the client receives 500 with a short text, and the traceback goes to the server terminal. Read it from the bottom: the last line names the error, and the lines above show where it happened.

## Examples

Run your start application with reload:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000 --reload --reload-dir inventory-service/steps/m00/start
```

Change the health status text, save, and request /health again without restarting. Then stop the server with Ctrl+C.

Now debug a route with a deliberate mistake, from the file buggy.py of the solution folder:

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/price")
def price():
    product = {"sku": "CBL-001", "priceCents": 1290}
    return {"price": product["price"]}
```

```bash
python -m uvicorn buggy:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Request it from a second terminal (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8000/price
```

## Expected results

With reload, saving prints a line that says that changes were detected, and the next request shows the new text. The buggy route answers 500 with the text Internal Server Error, and the server terminal shows something like this, shortened here:

```text
INFO:     127.0.0.1:50000 - "GET /price HTTP/1.1" 500 Internal Server Error
ERROR:    Exception in ASGI application
Traceback (most recent call last):
  ...
    return {"price": product["price"]}
                     ~~~~~~~^^^^^^^^^
KeyError: 'price'
```

The dictionary has the key priceCents, not price. The marker line under the code may differ between Python versions.

## Common errors

Looking for the cause in the curl output: the client only gets a generic text, and the cause is in the server terminal. Reading only the first line of the traceback: start from the last one. Nothing reloads: the file is outside --reload-dir or was not saved. A syntax error during reload: requests wait without an answer until you fix and save the file, and then Uvicorn tries again.

## Safety

Use --reload only during development. Do not send tracebacks to clients, because they reveal code and file paths, and do not write passwords or tokens to logs.

## Guided activity

Copy buggy.py to fixed.py in the same folder and fix the route there, so that it returns the price in cents. Run the same command with fixed:app instead of buggy:app, request /price and check that the log line now ends with 200 OK.

## Summary

Reload shortens the edit cycle, the access log shows which request failed, and the last line of the traceback says why.

## Navigation

[Guide](../../../README.md) · [Previous: Project Layout and the Inventory Service](../project-layout/README.md) · [Next: Calling Your API with curl and Python](../calling-your-api/README.md)
