# Pagination, Filtering and Sorting

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Implement limit and offset pagination with filters, sorting and total counts

## Prerequisites

[Response Headers and Location](../response-headers/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A list that grows needs pages. With `limit` and `offset`, the client says how many items it wants and how many to skip. The answer brings the items and also the `total`, so the client knows whether there is more.

Filters come before counting: `total` is the number of items that passed the filter, not the size of the table.

Paging only works with a fixed order. When two items tie, a second criterion that never repeats, such as the SKU, decides. A `Literal` limits the sort options to the ones you support.

## Examples

The products are filtered, sorted, counted and cut, in that order:

The example is the file `inventory-service/steps/m04/examples/pagination.py`:

```python
from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Pagination")


class Product(BaseModel):
    sku: str
    category: str
    price_cents: int


class ProductPage(BaseModel):
    items: list[Product]
    total: int
    limit: int
    offset: int


products = [
    Product(sku="CBL-001", category="cables", price_cents=1290),
    Product(sku="CBL-002", category="cables", price_cents=2490),
    Product(sku="CBL-003", category="cables", price_cents=1290),
    Product(sku="LMP-001", category="lighting", price_cents=8990),
]


@app.get("/products")
def list_products(
    category: str | None = None,
    sort: Literal["sku", "price_cents", "-price_cents"] = "sku",
    limit: Annotated[int, Query(ge=1, le=50)] = 2,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ProductPage:
    found = [p for p in products if category is None or p.category == category]
    found.sort(key=lambda p: p.sku)
    if sort != "sku":
        found.sort(key=lambda p: p.price_cents, reverse=sort.startswith("-"))
    return ProductPage(items=found[offset:offset + limit], total=len(found), limit=limit, offset=offset)
```

Run the example in one terminal:

```bash
python -m uvicorn pagination:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/products?offset=2"
curl "http://127.0.0.1:8000/products?category=cables&sort=-price_cents&limit=3"
curl "http://127.0.0.1:8000/products?offset=100"
curl -i "http://127.0.0.1:8000/products?sort=name"
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

```text
200 application/json
{"items":[{"sku":"CBL-001","category":"cables","price_cents":1290},{"sku":"CBL-002","category":"cables","price_cents":2490}],"total":4,"limit":2,"offset":0}

200 application/json
{"items":[{"sku":"CBL-003","category":"cables","price_cents":1290},{"sku":"LMP-001","category":"lighting","price_cents":8990}],"total":4,"limit":2,"offset":2}

200 application/json
{"items":[{"sku":"CBL-002","category":"cables","price_cents":2490},{"sku":"CBL-001","category":"cables","price_cents":1290},{"sku":"CBL-003","category":"cables","price_cents":1290}],"total":3,"limit":3,"offset":0}

200 application/json
{"items":[],"total":4,"limit":2,"offset":100}

422 application/json
{"detail":[{"type":"literal_error","loc":["query","sort"],"msg":"Input should be 'sku', 'price_cents' or '-price_cents'","input":"name","ctx":{"expected":"'sku', 'price_cents' or '-price_cents'"}}]}
```

The second page continues where the first stopped. In the sort by price, the two products of 1290 stay in SKU order. An offset beyond the end gives an empty list with 200, because the request is valid.

## Common errors

Counting after cutting: `total` becomes the page size. No fixed order: the same item appears on two pages and another on none. A very large offset in a database: it reads and discards everything before it; for long lists, a cursor based on the last item is faster.

## Safety

Always set a maximum for `limit`. Never pass the sort text directly to a database query: the closed list of options is what protects you.

## Guided activity

Work in the file `inventory-service/steps/m04/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Make GET /products return `ProductPage`, with items, total, limit and offset. Accept `sort` with the options `sku` and `-quantity`, and use the SKU to break ties.

## Summary

Filter, sort with a tie-breaker, count and only then cut the page.

## Navigation

[Guide](../../../README.md) · [Previous: Response Headers and Location](../response-headers/README.md) · [Next: Empty and Conditional Responses](../conditional-responses/README.md)
