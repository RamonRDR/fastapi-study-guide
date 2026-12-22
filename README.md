# FastAPI Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

**Study. Understand. Practice.**

A free, independent and trilingual FastAPI guide from Ramon Rodriguez Learning Hub: path operations and routing, Pydantic models and validation, dependency injection, errors and responses, persistence with SQLAlchemy and Alembic, authentication and authorization, testing basics, async work, and OpenAPI contracts. Practice builds a local inventory API on your own machine, bound to `127.0.0.1`, with SQLite and fictional data.

Status: in development. No release yet; modules M00 to M05 are published, the other modules are planned.

## Start here: M00 · Getting Started & Environment

1. [What FastAPI Is](modules/m00/what-is-fastapi/README.md)
2. [Python, Virtual Environments and Pinned Dependencies](modules/m00/python-environment/README.md)
3. [ASGI and the Uvicorn Server](modules/m00/asgi-and-uvicorn/README.md)
4. [Your First FastAPI Application](modules/m00/first-application/README.md)
5. [Interactive Docs: Swagger UI and ReDoc](modules/m00/interactive-docs/README.md)
6. [Project Layout and the Inventory Service](modules/m00/project-layout/README.md)
7. [Auto-reload, Logs and Debugging](modules/m00/reload-and-debugging/README.md)
8. [Calling Your API with curl and Python](modules/m00/calling-your-api/README.md)

## M01 · Path Operations & Routing

1. [Path Operations and HTTP Methods](modules/m01/path-operations/README.md)
2. [Path Parameters and Type Conversion](modules/m01/path-parameters/README.md)
3. [Query Parameters, Defaults and Optional Values](modules/m01/query-parameters/README.md)
4. [Validating Parameters with Path and Query](modules/m01/parameter-validation/README.md)
5. [Receiving a Request Body](modules/m01/request-body-basics/README.md)
6. [Choosing Status Codes](modules/m01/status-codes/README.md)
7. [Reading Headers and Cookies](modules/m01/headers-and-cookies/README.md)
8. [Route Order, Conflicts and Method Semantics](modules/m01/route-order-and-methods/README.md)

## M02 · Pydantic Models & Validation

1. [Pydantic v2 Models](modules/m02/pydantic-basics/README.md)
2. [Field Types and Constraints](modules/m02/field-types-and-constraints/README.md)
3. [Nested Models and Collections](modules/m02/nested-models/README.md)
4. [Field and Model Validators](modules/m02/validators/README.md)
5. [Separate Input and Output Models](modules/m02/input-output-models/README.md)
6. [Filtering Output with response_model](modules/m02/response-model/README.md)
7. [Reading Validation Errors (422)](modules/m02/validation-errors/README.md)
8. [Serialization, Aliases and JSON Mode](modules/m02/serialization/README.md)
9. [Partial Updates with PATCH](modules/m02/partial-updates/README.md)

## M03 · Dependencies & App Structure

1. [Dependency Injection with Depends](modules/m03/dependency-injection/README.md)
2. [Class Dependencies and Dependencies with yield](modules/m03/class-and-yield-dependencies/README.md)
3. [Sub-dependencies, Caching and Annotated Aliases](modules/m03/sub-dependencies/README.md)
4. [Organizing with APIRouter](modules/m03/routers/README.md)
5. [Settings and Environment Variables](modules/m03/settings/README.md)
6. [Lifespan: Startup and Shutdown](modules/m03/lifespan/README.md)
7. [Separating Routes, Services and Repositories](modules/m03/service-layer/README.md)

## M04 · Errors & Responses

1. [Raising HTTPException](modules/m04/http-exception/README.md)
2. [Custom Exception Handlers](modules/m04/exception-handlers/README.md)
3. [A Consistent Error Contract](modules/m04/error-contract/README.md)
4. [Response Classes and Media Types](modules/m04/response-classes/README.md)
5. [Response Headers and Location](modules/m04/response-headers/README.md)
6. [Pagination, Filtering and Sorting](modules/m04/pagination/README.md)
7. [Empty and Conditional Responses](modules/m04/conditional-responses/README.md)

## M05 · Persistence, ORM & Migrations

1. [SQLite and SQLAlchemy 2.x](modules/m05/sqlite-and-sqlalchemy/README.md)
2. [Declarative ORM Models](modules/m05/orm-models/README.md)
3. [One Session per Request](modules/m05/session-per-request/README.md)
4. [CRUD with select, insert, update and delete](modules/m05/crud-statements/README.md)
5. [Relationships and Loading Strategies](modules/m05/relationships/README.md)
6. [Transactions, Constraints and Integrity Errors](modules/m05/transactions-and-integrity/README.md)
7. [From ORM Objects to Response Models](modules/m05/orm-to-response-models/README.md)
8. [Migrations with Alembic](modules/m05/alembic-migrations/README.md)
9. [Evolving Data Safely](modules/m05/data-evolution/README.md)

## Project

- [Roadmap](docs/roadmap.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
