# Versioned Public Contract

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Publish a documented, versioned OpenAPI contract with a deprecation plan

## Prerequisites

[Contract and Regression Tests](../../modules/m07/contract-regression-tests/README.md), [Deprecation and Sunset](../../modules/m09/deprecation/README.md), with the environment active and the terminal in the repository folder. Recommended level: Senior.

## Scenario

Partners of the store already use version 1. It gives the price as a decimal number and does not show the quantity. You will publish version 2 with a better contract, without breaking anyone, and announce the end of version 1.

## Instructions

Work in the folder `projects/versioned-public-contract/start`. The file `test_project.py` is fixed: do not change it.

1. Read `start/contract.json`. It is the contract that the partners reviewed: do not change it.
2. Keep the answers of version 1 exactly as they are.
3. Create `/v2/products/{sku}`, with the price as an object with `cents` and `currency`, and with the quantity.
4. Create `/v2/products` with `items`, `total`, `limit` from 1 to 100 and `offset`.
5. Mark version 1 as deprecated, and send `Deprecation`, `Sunset` and a `Link` to the successor in its answers. The end comes after the deprecation. Use fictional dates.
6. Give stable operation IDs, and document the summary, description, tags, parameters, fields and the 404 of each operation.
7. Change the version of the document to 2.0.0.
8. Write, for the partners, a short plan with the dates, what changes and how to migrate.

## Expected results

Before the work, the fixed tests end with this summary:

```text
6 failed, 2 passed
```

The two tests that pass at the start guard version 1. If one of them fails, a partner would have a problem.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
8 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/versioned-public-contract/start
```

Also read `/docs` as someone who never saw the API. The plan of the last step is not tested: evaluate it with the rubric.

Look at `projects/versioned-public-contract/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/versioned-public-contract/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| Versions share the data and rules, and only the contract is different | 15 |
| The plan has dates, a way to measure who still uses version 1 and one example of migration | 15 |
| The document answers the questions of a new client | 15 |
| A change that breaks the contract would fail a test | 15 |

## Safety

A public contract is a promise. Do not document internal routes or fields, and use only fictional data in the examples.

## Navigation

[Guide](../../README.md) · [Previous: Tested Service Layer](../tested-service-layer/README.md) · [Next: Production Readiness Review](../production-readiness-review/README.md)
