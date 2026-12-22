# Preliminary foundation contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.1.0, accepted with the authorized squash of Sprint 01D. No integration is active.

## 1. Curriculum manifest

The canonical planned inventory is the [manifest](../../../../curriculum/manifest.json), checked against its [schema](../../../../schemas/curriculum-manifest.schema.json). It has 13 modules (M00–M12) and 106 entries: 78 lessons (M00–M09), 8 projects (M10), 12 reference categories (M11) and 8 assessment entries (M12).

- Entry IDs are stable and follow `mNN.semantic-slug`. They do not depend on translated titles, and changing one requires a reviewed migration.
- Orders start at 1, and entry order is the navigation order. Inside a lesson module, each lesson depends on the previous one, and the first lesson names its cross-module prerequisite.
- Prerequisites only point to earlier modules and earlier entries, so cycles are impossible.
- Titles and objectives exist in en, pt-BR and es, with the same number of objectives in each.
- Difficulty (foundational, intermediate, advanced, mixed) and recommended seniority (junior, mid-level, senior, all) are separate fields.
- The guide status is planned when no entry is published, in-progress when some are, and published when all are. Planned paths are reserved and must not exist yet. A published entry needs its three tracked, nonempty files, and a published lesson or project also needs the controlled structure of its type, which the validator enforces.

## 2. Localization

One semantic entry has three reserved paths; locales and platform variants do not multiply counts. Paths are canonical relative POSIX paths. Case-insensitive collisions, file/directory conflicts and Windows reserved device names are rejected. Public files never contain private Drive links.

## 3. FastAPI reference

12 reference categories with a planning budget of 100 logical entries: path operation parameters 10, Pydantic field options 10, dependency patterns 8, response classes 8, status codes and helpers 8, exceptions and handlers 8, security utilities 9, application and router options 9, middleware 6, testing utilities 8, SQLAlchemy patterns 8 and uvicorn options 8. Since Sprint 13, `reference/catalog.json` is the canonical source and the pages are generated from it. Each entry has a stable ID in the form `category.semantic-slug`, a name, a signature, a related lesson, an executable example and its purpose in the three languages; `object` names what the signature describes, `options` holds the values expected from a uvicorn command, and `onlyHere` marks an entry that no lesson teaches.

## 4. Assessment

The Standard inventory has quizzes 12/12/12, challenges 4/4/4, technical questions 8/8/8, projects 3/3/2 and mocks 1/1/1 of 30/45/60 minutes, ordered Junior/Mid-level/Senior. That is 75 assessment records plus eight projects, separate from the eight assessment navigation entries. Since Sprint 14, `quizzes/bank.json` and `challenges/catalog.json` are the canonical sources and the pages are generated from them. The IDs are `quiz.semantic-slug` and `challenge.semantic-slug`; the level, the difficulty and the related lesson are separate fields. A question has four options, one answer and, when the answer can be executed, its evidence in `check`. A challenge has fixed scenarios that compare status, selected headers and JSON bodies of an application that extends the Inventory Service. Since Sprint 15, `interviews/questions/bank.json` is the source of the technical questions, with IDs in the form `question.semantic-slug`: each one has a sample answer, three criteria of 0 to 2 points and a follow-up question. People give the points; no field stores an automatic grade. Since Sprint 16, `interviews/mocks/catalog.json` is the source of the mocks, with IDs in the form `mock.level`: five parts with minutes, a task and criteria; the technical questions are references to the bank, and the code to review has the evidence of its defects in `check`.

## 5. Inventory Service

The [service](../../../../inventory-service/app/main.py) 0.1.0 uses the pinned FastAPI stack and the [fictional dataset](../../../../inventory-service/data/inventory.json) 0.1.0, the same products as the Inventory Practice API of the HTTP & API Study Guide. It listens on `127.0.0.1` only (default port 8000, `--port` to change) and has no option to bind other interfaces. The dataset is validated at startup and nothing is written.

- `GET /health` returns `{"status": "ok", "serviceVersion": "0.1.0"}`.
- `GET /products` returns `items` and `total`.
- `GET /products/{sku}` returns one product. The SKU must match `^[A-Z]{3}-[0-9]{3}$`.
- Errors use `application/problem+json` with `type`, `title`, `status` and `detail`. An unknown SKU or path returns `404`. An invalid SKU returns `422` with an `errors` list that holds only `loc` and `type`, because Pydantic messages can change between versions. Other methods return `405` with a sorted `Allow` header.
- `GET /openapi.json` returns OpenAPI 3.1 with read-only operations only.

The [fixed contract cases](../../../../tests/fixtures/inventory-service/contract-cases.json) are checked with `urllib` against the running service. Later sprints extend the contract (writes, persistence, pagination, authentication, tests) through reviewed version bumps. The installed `TestClient` uses `httpx2`, added with its own approval in the testing module.

## 6. Compatibility

Python 3.12 with the hashed lock (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, Alembic 1.20.1, PyJWT 2.15.1, pwdlib 0.4.2 with argon2-cffi 25.1.0, python-multipart 0.0.37, httpx2 2.18.1, pytest 9.2.0). CI runs on Ubuntu and Windows, and weekly on macOS; other versions and platforms stay unverified until there is evidence.

## 7. Runtime boundaries

Local practice only, with fictional data and example tokens. No third-party APIs, real credentials, administrator rights, paid services, mandatory Docker or PostgreSQL, server-side learner code, simulator, AI grader or interviewer. Maintainer validators use only the Python standard library, and the schema evaluator supports a documented keyword subset and fails closed on unknown keywords.

## 8. Learning Hub integration

An independent trusted consumer with a versioned contract and an exact approved pin and lock. It rejects invalid IDs, duplicate JSON keys, unsafe paths, symlinks and submodules, missing, extra or changed content, unsupported versions and broken references. It never executes snapshot code, keeps the last accepted pin and tests rollback. Since Sprint 17, the [integration contract 1.0.0](../../learning-hub-foundation/integration-contract.md) defines the lock and the checks; it changes no registry, other guide, website or release.

## Verification

CI adds the curriculum contract to `Repository Quality` and the Inventory Service contract cases to `FastAPI Smoke` on every runner. Negative fixtures are synthetic mutations, not curriculum. Each PR still needs review on its exact HEAD, a separate audit, explicit squash authorization and post-merge verification.
