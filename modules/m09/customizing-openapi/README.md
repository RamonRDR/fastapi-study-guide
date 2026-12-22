# Customizing the OpenAPI Document

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Customize metadata, servers and the schema without breaking generation

## Prerequisites

[Documenting Operations](../documenting-operations/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Most of the customization is done in the arguments of `FastAPI`: `title`, `version`, `summary`, `license_info`, `servers` and `openapi_tags`. `version` is the version of your API, not the one of FastAPI.

The `operationId` is the name that generated clients give to their functions. The default one is long; `generate_unique_id_function` allows a short one. Each one must be unique, and changing it later breaks who generated a client.

For the rest, replace `app.openapi` with a function that calls `get_openapi`, changes the result and keeps it. Names created by you start with `x-`, as the standard requires.

## Examples

The example defines the data of the API, a short `operationId` and an extension:

The example is the file `inventory-service/steps/m09/examples/customizing.py`:

```python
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
```

Run the example in one terminal:

```bash
python -m uvicorn customizing:app --app-dir inventory-service/steps/m09/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/openapi.json
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"openapi":"3.1.0","info":{"title":"Inventory API","summary":"Stock of a fictional store.","license":{"name":"MIT","identifier":"MIT"},"version":"2.1.0","x-audience":"internal"},"servers":[{"url":"http://127.0.0.1:8000","description":"Local practice"}],"paths":{"/stock":{"get":{"summary":"Read Stock","operationId":"read_stock","responses":{"200":{"description":"Successful Response","content":{"application/json":{"schema":{"additionalProperties":{"type":"integer"},"type":"object","title":"Response Read Stock"}}}}}}}}}
```

The complete document is short because there is only one route. See `read_stock` as the `operationId`, the list `servers` and `x-audience` inside `info`.

## Common errors

Editing the document without starting from `get_openapi`: new routes stop appearing. Creating it on each request: keep it in `app.openapi_schema`. Two functions with the same name in different files: the `operationId` repeats, and FastAPI gives a warning.

## Safety

`servers` is public: do not put internal addresses there. The Try it out button sends real requests to the chosen server, so a production address in the documentation deserves attention.

## Guided activity

Work in the file `inventory-service/steps/m09/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m09/start --host 127.0.0.1 --port 8000
```

Add to `main.py` the summary, the servers and a function that uses the name of the route as the `operationId`. Confirm in `/openapi.json` that every route received a short and unique name.

## Summary

Use the arguments first, a function over `get_openapi` afterwards, and keep names stable.

## Navigation

[Guide](../../../README.md) · [Previous: Documenting Operations](../documenting-operations/README.md) · [Next: Reviewing a Contract Change](../contract-review/README.md)
