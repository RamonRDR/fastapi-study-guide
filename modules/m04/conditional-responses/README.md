# Empty and Conditional Responses

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Return 204 responses and handle ETag-based conditional requests with 304

## Prerequisites

[Pagination, Filtering and Sorting](../pagination/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Some answers have no body. 204 says that it worked and there is nothing to show. 304 says that the copy the client already has is still valid.

An ETag is a label for the current version of a resource. The client keeps it and sends it back in `If-None-Match`; if the label is the same, the server answers 304 and saves the transfer.

The same label protects writes. With `If-Match`, the client says which version it read; if the resource changed since then, the server answers 412, and nobody overwrites the work of another person without noticing.

## Examples

The header with the label is in a file, because it contains quotes and each terminal treats them differently. This works in every system:

The example is the file `inventory-service/steps/m04/examples/conditional_responses.py`:

```python
from threading import Lock
from typing import Annotated

from fastapi import FastAPI, Header, HTTPException, Response, status

app = FastAPI(title="Conditional responses")
product = {"name": "USB-C cable 1 m", "version": 1}
lock = Lock()


def current_etag() -> str:
    return f'"v{product["version"]}"'


@app.get("/product")
def read_product(response: Response, if_none_match: Annotated[str | None, Header()] = None):
    with lock:
        name, etag = product["name"], current_etag()
    if if_none_match == etag:
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers={"ETag": etag})
    response.headers["ETag"] = etag
    return {"name": name}


@app.put("/product", status_code=status.HTTP_204_NO_CONTENT)
def rename_product(name: str, if_match: Annotated[str, Header()]):
    # Compare and change in one step: another request must not run between the two.
    with lock:
        if if_match != current_etag():
            raise HTTPException(status.HTTP_412_PRECONDITION_FAILED, "The product changed. Read it again.")
        product.update(name=name, version=product["version"] + 1)
        etag = current_etag()
    return Response(status_code=status.HTTP_204_NO_CONTENT, headers={"ETag": etag})
```

This request uses the file `inventory-service/steps/m04/requests/if-none-match.txt`:

```text
If-None-Match: "v1"
```

This request uses the file `inventory-service/steps/m04/requests/if-match.txt`:

```text
If-Match: "v1"
```

Run the example in one terminal:

```bash
python -m uvicorn conditional_responses:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/product
curl -i http://127.0.0.1:8000/product -H "@inventory-service/steps/m04/requests/if-none-match.txt"
curl -i -X PUT "http://127.0.0.1:8000/product?name=USB-C%20cable" -H "@inventory-service/steps/m04/requests/if-match.txt"
curl -i -X PUT "http://127.0.0.1:8000/product?name=Old%20cable" -H "@inventory-service/steps/m04/requests/if-match.txt"
curl -i http://127.0.0.1:8000/product -H "@inventory-service/steps/m04/requests/if-none-match.txt"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
etag: "v1"
{"name":"USB-C cable 1 m"}

304
etag: "v1"

204
etag: "v2"

412 application/json
{"detail":"The product changed. Read it again."}

200 application/json
etag: "v2"
{"name":"USB-C cable"}
```

The first answer brought the label `"v1"`, and the second confirmed the copy with 304. The PUT with v1 worked and created v2. The second PUT still used v1, so it got 412. In the last request the old copy was no longer valid, and the full answer came back.

## Common errors

An ETag without the double quotes: they are part of the value. Sending a body with 304 or 204: these statuses do not allow one. Making `If-Match` optional when overwriting is a real risk: clients forget to send it. Comparing and changing in separate steps: two requests at the same time could both pass, so the example uses a lock. With a database, one conditional UPDATE does this job.

## Safety

The label should not reveal internal data. A hash of the public content or a version number is enough.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

In GET /products/{sku}, calculate the label with a hash of `product.model_dump_json()`, send it in `ETag` and answer 304 when `If-None-Match` is the same. Test it with curl: copy the label you received to a text file, in the same format as the example.

To compare with the reference, stop your server and run the solution:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/solution --host 127.0.0.1 --port 8000
```

Send these requests:

```bash
curl "http://127.0.0.1:8000/products?sort=-quantity&limit=2"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m04/requests/new-product.json"
curl -i -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d "@inventory-service/steps/m04/requests/new-product.json"
curl -i http://127.0.0.1:8000/products/ZZZ-999
curl -i http://127.0.0.1:8000/products/LMP-001
curl http://127.0.0.1:8000/products/LMP-001/label
```

The responses, in order:

```text
200 application/json
{"items":[{"sku":"CBL-001","name":"USB-C cable 1 m","quantity":120},{"sku":"LMP-001","name":"Desk lamp","quantity":15}],"total":3,"limit":2,"offset":0}

201 application/json
location: /products/CBL-002
{"sku":"CBL-002","name":"HDMI cable 2 m","quantity":40}

409 application/problem+json
{"type":"about:blank","title":"Conflict","status":409,"detail":"The SKU CBL-002 already exists."}

404 application/problem+json
{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has the SKU ZZZ-999."}

200 application/json
etag: "8128efdd129f5d2e"
{"sku":"LMP-001","name":"Desk lamp","quantity":15}

200 text/plain
LMP-001 | Desk lamp
```

## Summary

ETag identifies the version: `If-None-Match` saves transfers with 304, and `If-Match` avoids lost updates with 412.

## Navigation

[Guide](../../../README.md) · [Previous: Pagination, Filtering and Sorting](../pagination/README.md)
