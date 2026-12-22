# Migrations & Data Evolution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Evolve the schema with Alembic migrations and a safe data backfill

## Prerequisites

[Evolving Data Safely](../../modules/m05/data-evolution/README.md), with the environment active and the terminal in the repository folder. Recommended level: Mid-level.

## Scenario

Each product keeps the name of its supplier as text, so the same supplier appears written in different ways. The store wants a table of suppliers. The service cannot stop, and no data can be lost.

## Instructions

Work in the folder `projects/migrations-data-evolution/start`. The file `test_project.py` is fixed: do not change it.

1. Read `start/models.py` and the migration 0001. Do not change that migration: it already ran.
2. Write the migration 0002, which expands: create `supplier` with a unique name, add the optional `supplier_id` to `product` and fill both from `supplier_name`. Remove the spaces around the names, and leave empty names without a supplier. While both columns exist, the text is the source of truth: the new version of the service writes both.
3. Write the migration 0003, which contracts: link every product again from the text, because the previous version of the service may have created and changed rows in the meantime, then remove `supplier_name`.
4. Write the downgrade of both, which gives the text back.
5. Update the models, so that Alembic finds no difference between them and the migrations.

## Expected results

Before the work, the fixed tests end with this summary:

```text
8 failed
```

All the tests fail at the start, because the revision 0002 does not exist and the new tables are missing.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
8 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/migrations-data-evolution/start
```

Also run the migrations one by one on a practice database, and look at the rows between them.

Look at `projects/migrations-data-evolution/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/migrations-data-evolution/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| Each migration can run while the previous version of the service is still working | 15 |
| Running the copy again would not create duplicates | 15 |
| The downgrade was tested with data, and its limits are known | 15 |
| The constraints have names, and the database keeps the relation valid | 15 |

## Safety

The migrations of this project run only on SQLite files made for practice. Before changing real data, make a backup and test how to restore it.

## Navigation

[Guide](../../README.md) · [Previous: Authenticated Inventory](../authenticated-inventory/README.md) · [Next: Tested Service Layer](../tested-service-layer/README.md)
