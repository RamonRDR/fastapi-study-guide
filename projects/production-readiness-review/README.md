# Production Readiness Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review security, performance, tests and contract readiness without a real deployment

## Prerequisites

[Secrets, Rate Limits and Hardening](../../modules/m06/secrets-and-hardening/README.md), [Workers, Concurrency and Limits](../../modules/m08/workers-and-concurrency/README.md), with the environment active and the terminal in the repository folder. Recommended level: Senior.

## Scenario

Someone says that the service is ready for production, because it works on their computer. You are the reviewer. Find what would go wrong, order it by risk, fix it and say whether you approve. Nothing is deployed in this project.

## Instructions

Work in the folder `projects/production-readiness-review/start`. The file `test_project.py` is fixed: do not change it.

1. Read `start/main.py` before running the tests, and write what you find. For each problem, note the evidence, the consequence, the severity and the fix.
2. Look at four areas: security, performance, tests and contract. Compare your notes with the names of the fixed tests only after that.
3. Read the settings `INVENTORY_ADMIN_KEY`, `INVENTORY_ALLOWED_ORIGINS` and `INVENTORY_DATABASE_URL` from the `environment` parameter. Without a key of at least 32 characters, raise `RuntimeError`.
4. Fix the search, the limits, the validation, the answer for a duplicate and the unexpected error.
5. Leave out of the logs the headers and the query of each request.
6. Create `/ready`, which checks the database, and keep `/health` independent of it. Create the tables in the lifespan.
7. Make the slow supplier stop blocking the other requests.
8. Finish your review with the decision: approved, approved with conditions or refused, and what still has to be checked in a real environment.

## Expected results

Before the work, the fixed tests end with this summary:

```text
11 failed
```

No test passes at the start, although every route answers. A service that works is not the same as a service that is ready.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
11 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/production-readiness-review/start
```

The tests check the fixes, not your review. Evaluate the review with the rubric or with another person.

Look at `projects/production-readiness-review/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/production-readiness-review/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| The review has evidence and an order by risk, not only a list of opinions | 15 |
| Each fix solves the cause, and the smallest change was chosen | 15 |
| The limits of the review are clear: what was not verified, and how to verify it | 15 |
| The decision follows from the evidence | 15 |

## Safety

The application in `start` has errors on purpose. Never publish it and never copy parts of it. Its key is fictional.

## Navigation

[Guide](../../README.md) · [Previous: Versioned Public Contract](../versioned-public-contract/README.md)
