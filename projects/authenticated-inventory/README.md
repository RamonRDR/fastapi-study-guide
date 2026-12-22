# Authenticated Inventory

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Protect the Inventory Service with hashed passwords, tokens and scopes

## Prerequisites

[Scopes and Role-Based Authorization](../../modules/m06/scopes-and-roles/README.md), with the environment active and the terminal in the repository folder. Recommended level: Mid-level.

## Scenario

Today anyone who reaches the API can change the stock. The store has two people: Ana, a manager, reads and changes; Bruno, a viewer, only reads.

## Instructions

Work in the folder `projects/authenticated-inventory/start`. The file `test_project.py` is fixed: do not change it.

1. Read `start/users.py`. It has the fictional people and only the hashes of their passwords. The practice passwords are `practice-password-ana` and `practice-password-bruno`.
2. Create `POST /token` with the OAuth2 password form. A wrong password and an unknown user get the same 401.
3. Return a signed token that lives for at most one hour, with the user in `sub`, and answer with `Cache-Control: no-store`.
4. Give each role its scopes: `stock:read` for the viewer, and also `stock:write` for the manager. A login never gives more than the role allows.
5. Protect `GET /stock` and `PUT /stock/{sku}`. Without a valid token the answer is 401 with `WWW-Authenticate`; without the scope, 403.
6. Check the user on each request, so that a disabled person loses access immediately.
7. Read the signing key from `INVENTORY_SECRET_KEY`, and generate a random one when it is not defined.

## Expected results

Before the work, the fixed tests end with this summary:

```text
10 failed
```

No test passes at the start: there is no login yet, and the routes are open.

When the project is ready, all of them pass. The reference solution ends with this summary:

```text
10 passed
```

## Validation

Run the fixed tests of your work from the repository folder, after each step:

```bash
python -m pytest -q projects/authenticated-inventory/start
```

Also use the Authorize button of `/docs` with each person and compare what they can do.

Look at `projects/authenticated-inventory/solution` only after you finish. It is one possible answer, not the only one. To run its tests:

```bash
python -m pytest -q projects/authenticated-inventory/solution
```

## Rubric

Evaluate your own work. Give the full points only when you can show the evidence. From 80 points on, with all the fixed tests passing, the project is ready.

| Criterion | Points |
|---|---:|
| All the fixed tests pass, without changes in the fixed files | 40 |
| The key is never in the code, and a short key is refused | 15 |
| The answers do not tell whether a user exists | 15 |
| The permission is checked on the server for each route, and new routes are easy to protect | 15 |
| Nothing private is in the token or in the logs | 15 |

## Safety

The people, passwords and hashes are fictional and public: never use them elsewhere. A real system also needs HTTPS and a limit on login attempts.

## Navigation

[Guide](../../README.md) · [Previous: Persistent Catalog with SQLite](../persistent-catalog-sqlite/README.md) · [Next: Migrations & Data Evolution](../migrations-data-evolution/README.md)
