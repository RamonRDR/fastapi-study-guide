# Inventory CRUD API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build the Inventory Service CRUD endpoints with business rules, fixed tests and a rubric

## Prerequisites

[Partial Updates with PATCH](../../modules/m02/partial-updates/README.md), with the environment active and the terminal in the repository folder. Recommended level: Junior.

## Scenario

The fictional store controls its products on paper. It needs an API to register products, record what enters and leaves, and see what is running out. Everything stays in memory in this project.

## Instructions

Work in the folder `projects/inventory-crud-api/start`. The file `test_project.py` is fixed: do not change it.

1. Open `start/main.py`. It has a dictionary called `products` and the health route. Keep both.
2. Create `POST /products` with `sku`, `name` and `min_quantity`. A new product starts with quantity 0. Answer 201 with the `Location` header, and 409 when the SKU exists.
3. Create `GET /products/{sku}` and `GET /products`, ordered by SKU, with `limit`, `offset` and the filter `low_stock`, which shows the products below their minimum.
4. Create `PATCH /products/{sku}` for the name and the minimum. It changes only the fields that were sent and refuses null.
5. Create `POST /products/{sku}/movements` with `change`: positive for an entry, negative for an exit. The stock never goes below zero: answer 409. A change of zero is invalid data.
6. Create `DELETE /products/{sku}`. Only a product without stock can be deleted.

## Expected results

Before the work, the fixed tests end with this summary:

```text
12 failed, 1 passed
```

One test already passes, because an unknown address also answers 404. It does not prove that your route is right.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
13 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/inventory-crud-api/start
```

Also open `/docs`, create a product there and read the answers as a client would.

Look at `projects/inventory-crud-api/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/inventory-crud-api/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| Each error has the right status: 404, 409 or 422 | 15 |
| The request and response models are separate, and the quantity changes only through movements | 15 |
| The rules are in one place, without repeated code | 15 |
| Names and messages are clear to another person | 15 |

## Safety

The API has no login, so run it only on 127.0.0.1. Use fictional products.

## Navigation

[Guide](../../README.md) · [Next: Validation & Error Contract](../validation-error-contract/README.md)
