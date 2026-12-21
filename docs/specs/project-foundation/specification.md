# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target v1.0.0, public MIT, guide ID `fastapi-study-guide`, step 06 of the Junior Python Backend path. Learners can create and run a FastAPI application locally; declare path operations, parameters and status codes; model requests and responses with Pydantic v2 and handle validation errors; organize an application with dependencies, routers, settings and lifespan; return consistent errors, pagination and headers; persist data with SQLAlchemy 2.x and SQLite and evolve it with Alembic migrations; apply password hashing, the OAuth2 password flow, scopes and CORS safely; test endpoints with `TestClient` and dependency overrides; choose between sync and async code and use background tasks; and customize, review and version the OpenAPI contract. Evidence for the path: a CRUD inventory API with business rules, contracts and persistence, with security and basic tests from the start. Practice builds the Inventory Service with the pinned FastAPI stack on `127.0.0.1` with SQLite and fictional data. Docker, deployment and advanced testing belong to their own guides; GraphQL and WebSockets are compared briefly, not taught in depth. No public third-party APIs in practice or CI, real credentials, server-side learner code, AI grading or interviewer, paid service, mandatory Docker or PostgreSQL, or modifications to existing guides.

Architecture: localized Markdown is the learning source; a structured manifest (Sprint 01D) describes stable `mNN.semantic-slug` IDs, order, objectives and prerequisites under preliminary contracts. The Inventory Service, the canonical reference catalog (about 100 logical entries in 12 categories), assessment banks, schemas and validators evolve in their own sprints. Challenges are checked by fixed `TestClient` tests that compare status, selected headers and JSON bodies. Dependencies follow ADR-0003: exact pins, a hashed lock and a dedicated CI job. Trusted independent consumer, exact versions and external lock in Sprint 17; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate and activate only approved pins; retain the previous pin and test rollback. Mark unverified compatibility and distinguish evidence by Python version, package version and OS.

Standard: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2), 3 mocks (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. 75 assessment records plus 8 projects; locales and platform variants do not multiply counts. Difficulty and recommended seniority are distinct.

## Planned curriculum

- M00 Getting Started & Environment: 8
- M01 Path Operations & Routing: 8
- M02 Pydantic Models & Validation: 9
- M03 Dependencies & App Structure: 7
- M04 Errors & Responses: 7
- M05 Persistence, ORM & Migrations: 9
- M06 Authentication, Authorization & Security: 9
- M07 Testing FastAPI Apps: 7
- M08 Async, Background Tasks & Performance: 7
- M09 OpenAPI, Contracts & Versioning: 7
- M10 Practical Projects: 8
- M11 FastAPI Reference: 12
- M12 Practice & Technical Interviews: 8

Total: 106 planned entries (78 lessons, 8 projects, 12 reference categories, 8 assessment chapters), not completed.

## Practical projects

- Junior: Inventory CRUD API
- Junior: Validation & Error Contract
- Junior: Persistent Catalog with SQLite
- Mid-level: Authenticated Inventory
- Mid-level: Migrations & Data Evolution
- Mid-level: Tested Service Layer
- Senior: Versioned Public Contract
- Senior: Production Readiness Review

All projects use the Inventory Service and fictional data, and require instructions, expected results, validation and a rubric. The Senior review project assesses readiness without a real deployment.
