# Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Solve 12 practical challenges checked by fixed tests against the Inventory Service

## How to work

Each folder has `start.py`, where you work, and `solution.py`. Your code extends the application of the Inventory Service, so its products and error format are already there. Work in the root of the repository, with the environment of the lesson about the Python environment. The checker loads your file, makes fixed requests with `TestClient` and shows what is different. Data in memory starts again in each scenario.

## What is checked

The fixed cases in `challenges/catalog.json` compare the status, the headers named in the requirements and the JSON body. For errors, they compare the status and the format `application/problem+json`; the text of the error is your choice. There is more than one right solution.

## 1. Low stock report

Junior · Difficulty: Foundational · Lesson: [Query Parameters, Defaults and Optional Values](../modules/m01/query-parameters/README.md)

The store wants to know which products are about to end.

Requirements:

- `GET /reports/low-stock` returns a list of objects with only `sku` and `quantity`.
- The optional query parameter `maximum`, from 0 to 100, is the largest quantity in the report. The default is 20.
- The smallest quantity comes first. With the same quantity, use the order of the SKU.

Check your solution:

```bash
python -m scripts.challenge low-stock-report
```

[start.py](low-stock-report/start.py) · [Compare with a solution](low-stock-report/solution.py)

## 2. Products of a category

Junior · Difficulty: Foundational · Lesson: [Raising HTTPException](../modules/m04/http-exception/README.md)

A page of the store shows one category at a time.

Requirements:

- `GET /categories/{category}/products` returns `category`, `total` and `skus`, a list in alphabetical order.
- A category without products is answered with 404.
- The names are compared exactly: `Tools` is not `tools`.

Check your solution:

```bash
python -m scripts.challenge products-by-category
```

[start.py](products-by-category/start.py) · [Compare with a solution](products-by-category/solution.py)

## 3. Create a supplier

Junior · Difficulty: Intermediate · Lesson: [Receiving a Request Body](../modules/m01/request-body-basics/README.md)

The store needs to register its suppliers. Keep them in memory.

Requirements:

- `POST /suppliers` receives `code`, with exactly three uppercase letters, and `name`, with 1 to 80 characters. Another field is refused with 422.
- The answer is 201 with the supplier and the header `Location: /suppliers/{code}`.
- A code that exists is answered with 409, and the saved supplier does not change.
- `GET /suppliers/{code}` returns the supplier, or 404.

Check your solution:

```bash
python -m scripts.challenge create-supplier
```

[start.py](create-supplier/start.py) · [Compare with a solution](create-supplier/solution.py)

## 4. Public price list

Junior · Difficulty: Intermediate · Lesson: [Filtering Output with response_model](../modules/m02/response-model/README.md)

Partners receive the prices, but they must not see the stock.

Requirements:

- `GET /price-list` returns objects with only `sku` and `price`, in the order of the SKU.
- `price` is a text in units, with two decimal places: 1290 cents become `"12.90"`.
- The answer has the header `Cache-Control: max-age=300`.

Check your solution:

```bash
python -m scripts.challenge price-list
```

[start.py](price-list/start.py) · [Compare with a solution](price-list/solution.py)

## 5. Catalog with pages

Mid-level · Difficulty: Intermediate · Lesson: [Pagination, Filtering and Sorting](../modules/m04/pagination/README.md)

The catalog will grow, so it needs pages and a link to the next one.

Requirements:

- `GET /catalog` returns `items`, the SKUs of the page in alphabetical order, and `total`, the number of all the products.
- `offset` starts at 0, which is the default. `limit` goes from 1 to 5, and the default is 2.
- When there is a next page, the header `Link` has the form `</catalog?offset=2&limit=2>; rel="next"`. The last page does not have the header.

Check your solution:

```bash
python -m scripts.challenge paginated-catalog
```

[start.py](paginated-catalog/start.py) · [Compare with a solution](paginated-catalog/solution.py)

## 6. Conditional reading

Mid-level · Difficulty: Intermediate · Lesson: [Empty and Conditional Responses](../modules/m04/conditional-responses/README.md)

Clients read the same product many times. Do not send again what they already have.

Requirements:

- `GET /catalog/{sku}` returns the complete product, or 404.
- The header `ETag` is `"{sku}-{priceCents}-{quantity}"`, with the double quotes.
- When `If-None-Match` has this value, the answer is 304, without a body and with the same `ETag`. The header can also have a list separated by commas, the prefix `W/`, or `*`.

Check your solution:

```bash
python -m scripts.challenge conditional-product
```

[start.py](conditional-product/start.py) · [Compare with a solution](conditional-product/solution.py)

## 7. Protected change of stock

Mid-level · Difficulty: Intermediate · Lesson: [API Keys and Security Headers](../modules/m06/api-keys-and-security-headers/README.md)

Everyone can read the stock, but only the warehouse system can change it.

Requirements:

- `GET /stock/{sku}` returns `sku` and `quantity`, or 404.
- `PUT /stock/{sku}` receives `quantity`, zero or more, and returns the new stock, or 404.
- The change requires the header `X-API-Key` with the value of the environment variable `INVENTORY_API_KEY`, which the checker defines. Without the right key, the answer is 401 with `WWW-Authenticate: APIKey`.
- The key is checked first: a client without it does not learn whether the product exists or the quantity is valid. The exception is a body that is not JSON: FastAPI reads the body before the dependencies and answers 422, and the checker does not test this case.

Check your solution:

```bash
python -m scripts.challenge protected-stock
```

[start.py](protected-stock/start.py) · [Compare with a solution](protected-stock/solution.py)

## 8. Partial update

Mid-level · Difficulty: Intermediate · Lesson: [Partial Updates with PATCH](../modules/m02/partial-updates/README.md)

An editor changes the name or the price of a product without sending everything.

Requirements:

- `PATCH /drafts/{sku}` receives `name`, not empty, and `priceCents`, zero or more. Both are optional.
- Only the fields that were sent change. The answer is the complete product, or 404.
- `null` and any other field, such as `quantity`, are refused with 422, and nothing changes.
- `GET /drafts/{sku}` returns the current product. `GET /products/{sku}` does not change.

Check your solution:

```bash
python -m scripts.challenge partial-update
```

[start.py](partial-update/start.py) · [Compare with a solution](partial-update/solution.py)

## 9. Orders without duplicates

Senior · Difficulty: Advanced · Lesson: [Transactions, Constraints and Integrity Errors](../modules/m05/transactions-and-integrity/README.md)

A client that receives no answer sends the order again. The second attempt must not take the stock twice.

Requirements:

- `POST /orders` receives `sku` and `quantity`, one or more, and requires the header `Idempotency-Key`. The answer is 201 with `id`, `sku` and `quantity`. The first `id` is 1.
- The same key with the same order returns the first answer again, with the header `Idempotent-Replayed: true`, and the stock does not change.
- The same key with another order is answered with 409. A product that does not exist gives 404, and an order larger than the stock gives 409.
- A refused order does not use the key. `GET /stock/{sku}` returns only the number of units.

Check your solution:

```bash
python -m scripts.challenge idempotent-orders
```

[start.py](idempotent-orders/start.py) · [Compare with a solution](idempotent-orders/solution.py)

## 10. Two people, one product

Senior · Difficulty: Advanced · Lesson: [Transactions, Constraints and Integrity Errors](../modules/m05/transactions-and-integrity/README.md)

Two employees open the same product and save different counts. The second one must know that the stock changed.

Requirements:

- `GET /stock/{sku}` returns `quantity` and an `ETag` with the version of the product. The first version is `"1"`, with the double quotes.
- `PUT /stock/{sku}` receives `quantity`, zero or more, and the header `If-Match` with the version that was read. The answer has the new `quantity` and the new `ETag`.
- Without `If-Match`, the answer is 428. With another version, it is 412. In both cases, nothing changes.
- Each product has its own version. An unknown product gives 404.

Check your solution:

```bash
python -m scripts.challenge optimistic-locking
```

[start.py](optimistic-locking/start.py) · [Compare with a solution](optimistic-locking/solution.py)

## 11. Retire an old operation

Senior · Difficulty: Intermediate · Lesson: [Deprecation and Sunset](../modules/m09/deprecation/README.md)

Version 1 returns the price as a decimal number. Create version 2 and announce the end of the first one, without breaking its clients.

Requirements:

- `GET /v1/prices/{sku}` returns `sku` and `price`, a number in units, such as 12.9.
- `GET /v2/prices/{sku}` returns `sku`, `priceCents` and `currency`, always `EUR`. In both versions, an unknown product gives 404.
- The 200 answers of version 1 have `Deprecation: @1767225600` (1 January 2026), `Sunset: Fri, 01 Jan 2027 00:00:00 GMT` and `Link: </v2/prices/{sku}>; rel="successor-version"`, with the SKU of the request. Version 2 does not have these headers.
- In the OpenAPI document, only version 1 is marked as `deprecated`.

Check your solution:

```bash
python -m scripts.challenge deprecated-price
```

[start.py](deprecated-price/start.py) · [Compare with a solution](deprecated-price/solution.py)

## 12. Signed webhook

Senior · Difficulty: Advanced · Lesson: [Security Fundamentals for APIs](../modules/m06/security-fundamentals/README.md)

The warehouse system sends a message when it counts the stock. Accept only messages that it signed.

Requirements:

- `POST /webhooks/stock` receives a JSON body with `sku` and `quantity`, zero or more, and changes the stock. The answer is 204, without a body.
- The header `X-Signature` is `sha256=` and the HMAC-SHA256 of the exact bytes of the body, in hexadecimal. The key is the environment variable `WEBHOOK_SECRET`, which the checker defines.
- A missing or wrong signature gives 401 with `WWW-Authenticate: Signature`, even when the body is not valid.
- With the right signature, an invalid body gives 422 and an unknown product gives 404. `GET /stock/{sku}` returns only the number of units.

Check your solution:

```bash
python -m scripts.challenge signed-webhook
```

[start.py](signed-webhook/start.py) · [Compare with a solution](signed-webhook/solution.py)

## Navigation

[Guide](../README.md) · [Previous: Senior Quiz](../quizzes/senior/README.md) · [Next: Technical Interview Questions](../interviews/questions/README.md)
