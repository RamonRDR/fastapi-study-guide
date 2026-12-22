# Tested Service Layer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Cover the service layer and endpoints with TestClient, dependency overrides and an isolated database

## Prerequisites

[Separating Routes, Services and Repositories](../../modules/m03/service-layer/README.md), [Testing with an Isolated Database](../../modules/m07/database-tests/README.md), with the environment active and the terminal in the repository folder. Recommended level: Mid-level.

## Scenario

The reservations work, but nobody dares to change them, because there are no tests. This time the application is ready and correct. Your work is to write tests that would notice an error.

## Instructions

Work in the folder `projects/tested-service-layer/start`. The file `test_project.py` is fixed: do not change it.

1. Read `start/service.py` and `start/main.py`. Do not change them.
2. Write your tests in `start/test_reservations.py`.
3. Give each test an isolated database in memory, with known products.
4. Test the service directly, with a fake notifier that keeps the warnings it receives.
5. Test the routes with `TestClient` and `dependency_overrides`. Clean the overrides at the end.
6. Look for the limits: the last unit, one unit more, zero, and the exact point where the warning starts.
7. Test two reservations at the same time, without threads: one session reads the product and keeps it in a variable, another session reserves, and then the first one reserves.
8. Run the fixed tests. They copy the application to a temporary folder, put one error in it at a time and check that your tests fail.

## Expected results

Before the work, the fixed tests end with this summary:

```text
9 failed, 2 passed
```

The two tests that pass at the start only say that the example test works. The other nine are errors that no test notices yet.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
22 passed
```

Your own tests change this number: the ten fixed tests must pass, plus yours.

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/tested-service-layer/start
```

Also put an error of your own in the application, see your tests fail, and undo it.

Look at `projects/tested-service-layer/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/tested-service-layer/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| Each test has one reason to fail, and its name says which | 15 |
| The tests do not depend on order, on time or on the real database | 15 |
| The fake replaces only what is external | 15 |
| Status, body and saved data are checked, not only the status | 15 |

## Safety

The overrides and the database in memory keep the tests away from real data. Never point a test suite to a database that someone uses.

## Navigation

[Guide](../../README.md) · [Previous: Migrations & Data Evolution](../migrations-data-evolution/README.md) · [Next: Versioned Public Contract](../versioned-public-contract/README.md)
