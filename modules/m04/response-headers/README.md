# Response Headers and Location

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Set response headers, including Location for created resources

## Prerequisites

[Response Classes and Media Types](../response-classes/README.md), with the environment active and the terminal in the repository folder.

## Concepts

Headers say things about the response: where the new resource is, for how long it can be stored, which cookie to keep. Declare an argument of type `Response` and change its headers; FastAPI joins them to the normal answer.

After a creation, 201 usually comes with `Location`, the address of the new resource. `app.url_path_for` builds it from the name of the route function, so the address follows any change in the path.

`Cache-Control` tells browsers and proxies whether they may reuse the answer. `set_cookie` writes the Set-Cookie header with its protection options.

## Examples

Caching, the address of a created product and a cookie:

The example is the file `inventory-service/steps/m04/examples/response_headers.py`:

```python
from fastapi import FastAPI, HTTPException, Response, status

app = FastAPI(title="Response headers")
products = {1: "USB-C cable 1 m"}


@app.get("/products/{product_id}")
def read_product(product_id: int, response: Response):
    if product_id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    response.headers["Cache-Control"] = "private, max-age=60"
    return {"id": product_id, "name": products[product_id]}


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(name: str, response: Response):
    product_id = max(products) + 1
    products[product_id] = name
    response.headers["Location"] = app.url_path_for("read_product", product_id=product_id)
    return {"id": product_id, "name": name}


@app.get("/theme")
def choose_theme(response: Response):
    response.set_cookie("theme", "dark", max_age=3600, httponly=True, samesite="lax")
    return {"theme": "dark"}
```

Run the example in one terminal:

```bash
python -m uvicorn response_headers:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/products/1
curl -i -X POST "http://127.0.0.1:8000/products?name=HDMI%20cable"
curl http://127.0.0.1:8000/products/2
curl -i http://127.0.0.1:8000/theme
curl -i http://127.0.0.1:8000/products/9
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
cache-control: private, max-age=60
{"id":1,"name":"USB-C cable 1 m"}

201 application/json
location: /products/2
{"id":2,"name":"HDMI cable"}

200 application/json
{"id":2,"name":"HDMI cable"}

200 application/json
set-cookie: theme=dark; HttpOnly; Max-Age=3600; Path=/; SameSite=lax
{"theme":"dark"}

404 application/json
{"detail":"Product not found."}
```

The value in `location` works: the next request used it and found the product. The cookie came with HttpOnly, an expiry of one hour and SameSite. An unknown product receives 404.

## Common errors

Changing the `Response` argument and returning another response object: the headers of the first are lost, so set them on the one you return. Writing the address by hand: it goes wrong when a prefix changes. Caching private data with public: a shared proxy could deliver it to someone else.

## Safety

Session cookies need `httponly`, `samesite` and, outside your computer, `secure=True`. For answers with personal data, use `Cache-Control: no-store`.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Make POST /products answer with `Location`, built with `app.url_path_for("read_product", sku=product.sku)`. Request the address you received and confirm that it answers 200.

## Summary

Use the `Response` argument for headers, `url_path_for` for addresses and the protection options in cookies.

## Navigation

[Guide](../../../README.md) · [Previous: Response Classes and Media Types](../response-classes/README.md) · [Next: Pagination, Filtering and Sorting](../pagination/README.md)
