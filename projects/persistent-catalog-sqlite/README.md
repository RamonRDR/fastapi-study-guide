# Persistent Catalog with SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Persist the catalog in SQLite with SQLAlchemy 2.x without changing the API contract

## Prerequisites

[From ORM Objects to Response Models](../../modules/m05/orm-to-response-models/README.md), with the environment active and the terminal in the repository folder. Recommended level: Junior.

## Scenario

The catalog works, but a restart loses everything. Clients already use it, so the answers cannot change: only the place where the data lives changes.

## Instructions

Work in the folder `projects/persistent-catalog-sqlite/start`. The file `test_project.py` is fixed: do not change it.

1. Open `start/main.py`. The tests call `create_app(database_url)`, so keep this function and its parameter.
2. Create the SQLAlchemy models for the tables `product` and `tag`. A product has many tags, and their order does not change.
3. Create the tables in the lifespan, and give each request its own session through a dependency.
4. Change each route to use the database. Keep the same status, fields and messages.
5. Let the database protect the data: a unique SKU and a quantity that is never negative.
6. Record a movement with one `UPDATE` that calculates in the database, so that two requests at the same time do not lose stock.

## Expected results

Before the work, the fixed tests end with this summary:

```text
2 failed, 5 passed
```

Five tests pass at the start, because they describe the contract that must not change. The two that fail are about data that survives and rules in the database.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
7 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/persistent-catalog-sqlite/start
```

Also start the application, create a product, restart it and read the product again.

Look at `projects/persistent-catalog-sqlite/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/persistent-catalog-sqlite/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| The models of the database and of the contract are separate | 15 |
| The database refuses invalid data even without the application | 15 |
| Each session is closed, and an error undoes the transaction | 15 |
| The list reads the tags without one query per product | 15 |

## Safety

The file `inventory-project.db` is a practice database, ignored by Git. Delete it when you want to start again.

## Navigation

[Guide](../../README.md) · [Previous: Validation & Error Contract](../validation-error-contract/README.md) · [Next: Authenticated Inventory](../authenticated-inventory/README.md)
