# FastAPI Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

**Study. Understand. Practice.**

A free, independent and trilingual FastAPI guide from Ramon Rodriguez Learning Hub: path operations and routing, Pydantic models and validation, dependency injection, errors and responses, persistence with SQLAlchemy and Alembic, authentication and authorization, testing basics, async work, and OpenAPI contracts. Practice builds a local inventory API on your own machine, bound to `127.0.0.1`, with SQLite and fictional data.

Status: in development. No release yet; the 13 modules, M00 to M12, are published.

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

## M06 · Authentication, Authorization & Security

1. [Security Fundamentals for APIs](modules/m06/security-fundamentals/README.md)
2. [Password Hashing](modules/m06/password-hashing/README.md)
3. [The OAuth2 Password Flow](modules/m06/oauth2-password-flow/README.md)
4. [Issuing and Validating Tokens](modules/m06/tokens/README.md)
5. [The Current User Dependency](modules/m06/current-user/README.md)
6. [Scopes and Role-Based Authorization](modules/m06/scopes-and-roles/README.md)
7. [API Keys and Security Headers](modules/m06/api-keys-and-security-headers/README.md)
8. [CORS Configuration](modules/m06/cors/README.md)
9. [Secrets, Rate Limits and Hardening](modules/m06/secrets-and-hardening/README.md)

## M07 · Testing FastAPI Apps

1. [A Testing Strategy for APIs](modules/m07/testing-strategy/README.md)
2. [Testing with TestClient](modules/m07/test-client/README.md)
3. [Dependency Overrides](modules/m07/dependency-overrides/README.md)
4. [Testing with an Isolated Database](modules/m07/database-tests/README.md)
5. [Testing Authentication and Authorization](modules/m07/testing-auth/README.md)
6. [Fixtures, Factories and Fictional Data](modules/m07/fixtures-and-factories/README.md)
7. [Contract and Regression Tests](modules/m07/contract-regression-tests/README.md)

## M08 · Async, Background Tasks & Performance

1. [Sync or Async Path Operations](modules/m08/sync-vs-async/README.md)
2. [The Event Loop and Blocking Calls](modules/m08/event-loop-and-blocking/README.md)
3. [Background Tasks](modules/m08/background-tasks/README.md)
4. [Streaming and Large Responses](modules/m08/streaming-responses/README.md)
5. [Middleware and Request Timing](modules/m08/middleware/README.md)
6. [Measuring Performance](modules/m08/measuring-performance/README.md)
7. [Workers, Concurrency and Limits](modules/m08/workers-and-concurrency/README.md)

## M09 · OpenAPI, Contracts & Versioning

1. [How FastAPI Generates OpenAPI](modules/m09/openapi-generation/README.md)
2. [Documenting Operations](modules/m09/documenting-operations/README.md)
3. [Customizing the OpenAPI Document](modules/m09/customizing-openapi/README.md)
4. [Reviewing a Contract Change](modules/m09/contract-review/README.md)
5. [API Versioning Strategies](modules/m09/versioning-strategies/README.md)
6. [Deprecation and Sunset](modules/m09/deprecation/README.md)
7. [GraphQL and WebSockets in Brief](modules/m09/graphql-and-websockets/README.md)

## M10 · Practical Projects

1. [Inventory CRUD API](projects/inventory-crud-api/README.md) · Junior
2. [Validation & Error Contract](projects/validation-error-contract/README.md) · Junior
3. [Persistent Catalog with SQLite](projects/persistent-catalog-sqlite/README.md) · Junior
4. [Authenticated Inventory](projects/authenticated-inventory/README.md) · Mid-level
5. [Migrations & Data Evolution](projects/migrations-data-evolution/README.md) · Mid-level
6. [Tested Service Layer](projects/tested-service-layer/README.md) · Mid-level
7. [Versioned Public Contract](projects/versioned-public-contract/README.md) · Senior
8. [Production Readiness Review](projects/production-readiness-review/README.md) · Senior

## M11 · FastAPI Reference

1. [Path Operation Parameters](reference/path-operation-parameters/README.md)
2. [Pydantic Field Options](reference/pydantic-field-options/README.md)
3. [Dependency Patterns](reference/dependency-patterns/README.md)
4. [Response Classes](reference/response-classes/README.md)
5. [Status Codes and Helpers](reference/status-helpers/README.md)
6. [Exceptions and Handlers](reference/exceptions-and-handlers/README.md)
7. [Security Utilities](reference/security-utilities/README.md)
8. [Application and Router Options](reference/app-and-router-options/README.md)
9. [Middleware](reference/middleware/README.md)
10. [Testing Utilities](reference/testing-utilities/README.md)
11. [SQLAlchemy Patterns](reference/sqlalchemy-patterns/README.md)
12. [Uvicorn Options](reference/uvicorn-options/README.md)

## M12 · Practice & Technical Interviews

1. [Junior Quiz](quizzes/junior/README.md)
2. [Mid-level Quiz](quizzes/mid/README.md)
3. [Senior Quiz](quizzes/senior/README.md)
4. [Challenges](challenges/README.md)
5. [Technical Interview Questions](interviews/questions/README.md)
6. [Junior Mock Interview](interviews/mocks/junior/README.md)
7. [Mid-level Mock Interview](interviews/mocks/mid/README.md)
8. [Senior Mock Interview](interviews/mocks/senior/README.md)

## Project

- [Roadmap](docs/roadmap.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
