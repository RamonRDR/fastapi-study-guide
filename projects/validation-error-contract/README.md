# Validation & Error Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Apply strict validation and one consistent error contract across the Inventory Service

## Prerequisites

[A Consistent Error Contract](../../modules/m04/error-contract/README.md), with the environment active and the terminal in the repository folder. Recommended level: Junior.

## Scenario

Two teams use the API and complain about the same thing: each error has a different format, and wrong data is accepted. You will define what is valid and give every error one format.

## Instructions

Work in the folder `projects/validation-error-contract/start`. The file `test_project.py` is fixed: do not change it.

1. Open `start/main.py`. The routes work, but accept almost anything.
2. Make the model of the new product strict: SKU with three letters, a hyphen and three digits; name from 1 to 80 characters, without spaces around it; quantity as a real integer from 0 to 100000; no unknown fields.
3. Answer every error as `application/problem+json` with exactly these fields: `type`, `title`, `status`, `detail`, `code` and `errors`.
4. Use the codes `invalid_data`, `product_not_found`, `duplicate_sku` and `unexpected_error`. For the errors of the framework, use the name of the status, such as `method_not_allowed`.
5. In invalid data, `errors` lists the `field`, such as `body.sku`, and the `code` given by Pydantic. Never repeat the refused value.
6. Keep the route `/reports/stock-value` as it is. It fails on purpose, and the client must not see why.
7. Document the errors of each route in OpenAPI with one model and the media type `application/problem+json`.

## Expected results

Before the work, the fixed tests end with this summary:

```text
11 failed, 1 passed
```

The test that passes at the start guards the valid product. It must keep passing while you make the rules stricter.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
12 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/validation-error-contract/start
```

Also send broken JSON by hand and read the answer: it must have the same format.

Look at `projects/validation-error-contract/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/validation-error-contract/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| A client can decide by `code`, without reading the text | 15 |
| No answer shows internal details or the refused value | 15 |
| The error format is built in one function | 15 |
| The business errors do not depend on HTTP code inside the routes | 15 |

## Safety

Error answers and logs may carry private data. Send only fictional values, and look at what your handlers write.

## Navigation

[Guide](../../README.md) · [Previous: Inventory CRUD API](../inventory-crud-api/README.md) · [Next: Persistent Catalog with SQLite](../persistent-catalog-sqlite/README.md)
