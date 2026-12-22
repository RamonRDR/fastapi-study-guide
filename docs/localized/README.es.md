# FastAPI Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estudia. Comprende. Practica.**

Una guía gratuita, independiente y trilingüe de FastAPI del Ramon Rodriguez Learning Hub: path operations y enrutamiento, modelos y validación con Pydantic, inyección de dependencias, errores y respuestas, persistencia con SQLAlchemy y Alembic, autenticación y autorización, nociones de pruebas, trabajo asíncrono y contratos OpenAPI. La práctica construye una API de inventario local, en tu propia máquina, vinculada a `127.0.0.1`, con SQLite y datos ficticios.

Estado: en desarrollo. Aún sin release; los 13 módulos, M00 a M12, están publicados.

## Empieza aquí: M00 · Primeros pasos y entorno

1. [Qué es FastAPI](../../modules/m00/what-is-fastapi/README.es.md)
2. [Python, entornos virtuales y dependencias fijadas](../../modules/m00/python-environment/README.es.md)
3. [ASGI y el servidor Uvicorn](../../modules/m00/asgi-and-uvicorn/README.es.md)
4. [Tu primera aplicación FastAPI](../../modules/m00/first-application/README.es.md)
5. [Documentación interactiva: Swagger UI y ReDoc](../../modules/m00/interactive-docs/README.es.md)
6. [Estructura del proyecto y el Inventory Service](../../modules/m00/project-layout/README.es.md)
7. [Recarga automática, logs y depuración](../../modules/m00/reload-and-debugging/README.es.md)
8. [Llamar a tu API con curl y Python](../../modules/m00/calling-your-api/README.es.md)

## M01 · Path operations y enrutamiento

1. [Path operations y métodos HTTP](../../modules/m01/path-operations/README.es.md)
2. [Parámetros de path y conversión de tipos](../../modules/m01/path-parameters/README.es.md)
3. [Parámetros de query, valores por defecto y opcionales](../../modules/m01/query-parameters/README.es.md)
4. [Validar parámetros con Path y Query](../../modules/m01/parameter-validation/README.es.md)
5. [Recibir un cuerpo de solicitud](../../modules/m01/request-body-basics/README.es.md)
6. [Elegir códigos de estado](../../modules/m01/status-codes/README.es.md)
7. [Leer headers y cookies](../../modules/m01/headers-and-cookies/README.es.md)
8. [Orden de rutas, conflictos y semántica de los métodos](../../modules/m01/route-order-and-methods/README.es.md)

## M02 · Modelos Pydantic y validación

1. [Modelos de Pydantic v2](../../modules/m02/pydantic-basics/README.es.md)
2. [Tipos de campo y restricciones](../../modules/m02/field-types-and-constraints/README.es.md)
3. [Modelos anidados y colecciones](../../modules/m02/nested-models/README.es.md)
4. [Validadores de campo y de modelo](../../modules/m02/validators/README.es.md)
5. [Modelos separados de entrada y salida](../../modules/m02/input-output-models/README.es.md)
6. [Filtrar la salida con response_model](../../modules/m02/response-model/README.es.md)
7. [Leer errores de validación (422)](../../modules/m02/validation-errors/README.es.md)
8. [Serialización, alias y modo JSON](../../modules/m02/serialization/README.es.md)
9. [Actualizaciones parciales con PATCH](../../modules/m02/partial-updates/README.es.md)

## M03 · Dependencias y estructura de la aplicación

1. [Inyección de dependencias con Depends](../../modules/m03/dependency-injection/README.es.md)
2. [Dependencias de clase y dependencias con yield](../../modules/m03/class-and-yield-dependencies/README.es.md)
3. [Subdependencias, caché y alias con Annotated](../../modules/m03/sub-dependencies/README.es.md)
4. [Organizar con APIRouter](../../modules/m03/routers/README.es.md)
5. [Configuración y variables de entorno](../../modules/m03/settings/README.es.md)
6. [Lifespan: arranque y cierre](../../modules/m03/lifespan/README.es.md)
7. [Separar rutas, servicios y repositorios](../../modules/m03/service-layer/README.es.md)

## M04 · Errores y respuestas

1. [Lanzar HTTPException](../../modules/m04/http-exception/README.es.md)
2. [Manejadores de excepciones personalizados](../../modules/m04/exception-handlers/README.es.md)
3. [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)
4. [Clases de respuesta y media types](../../modules/m04/response-classes/README.es.md)
5. [Headers de respuesta y Location](../../modules/m04/response-headers/README.es.md)
6. [Paginación, filtros y ordenación](../../modules/m04/pagination/README.es.md)
7. [Respuestas vacías y condicionales](../../modules/m04/conditional-responses/README.es.md)

## M05 · Persistencia, ORM y migraciones

1. [SQLite y SQLAlchemy 2.x](../../modules/m05/sqlite-and-sqlalchemy/README.es.md)
2. [Modelos ORM declarativos](../../modules/m05/orm-models/README.es.md)
3. [Una sesión por solicitud](../../modules/m05/session-per-request/README.es.md)
4. [CRUD con select, insert, update y delete](../../modules/m05/crud-statements/README.es.md)
5. [Relaciones y estrategias de carga](../../modules/m05/relationships/README.es.md)
6. [Transacciones, restricciones y errores de integridad](../../modules/m05/transactions-and-integrity/README.es.md)
7. [De objetos ORM a modelos de respuesta](../../modules/m05/orm-to-response-models/README.es.md)
8. [Migraciones con Alembic](../../modules/m05/alembic-migrations/README.es.md)
9. [Evolucionar datos con seguridad](../../modules/m05/data-evolution/README.es.md)

## M06 · Autenticación, autorización y seguridad

1. [Fundamentos de seguridad para APIs](../../modules/m06/security-fundamentals/README.es.md)
2. [Hash de contraseñas](../../modules/m06/password-hashing/README.es.md)
3. [El flujo OAuth2 password](../../modules/m06/oauth2-password-flow/README.es.md)
4. [Emitir y validar tokens](../../modules/m06/tokens/README.es.md)
5. [La dependencia del usuario actual](../../modules/m06/current-user/README.es.md)
6. [Scopes y autorización por roles](../../modules/m06/scopes-and-roles/README.es.md)
7. [API keys y headers de seguridad](../../modules/m06/api-keys-and-security-headers/README.es.md)
8. [Configuración de CORS](../../modules/m06/cors/README.es.md)
9. [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

## M07 · Pruebas de aplicaciones FastAPI

1. [Una estrategia de pruebas para APIs](../../modules/m07/testing-strategy/README.es.md)
2. [Probar con TestClient](../../modules/m07/test-client/README.es.md)
3. [Sobrescritura de dependencias](../../modules/m07/dependency-overrides/README.es.md)
4. [Probar con una base de datos aislada](../../modules/m07/database-tests/README.es.md)
5. [Probar autenticación y autorización](../../modules/m07/testing-auth/README.es.md)
6. [Fixtures, factories y datos ficticios](../../modules/m07/fixtures-and-factories/README.es.md)
7. [Pruebas de contrato y de regresión](../../modules/m07/contract-regression-tests/README.es.md)

## M08 · Async, tareas en segundo plano y rendimiento

1. [Path operations síncronas o asíncronas](../../modules/m08/sync-vs-async/README.es.md)
2. [El event loop y las llamadas bloqueantes](../../modules/m08/event-loop-and-blocking/README.es.md)
3. [Tareas en segundo plano](../../modules/m08/background-tasks/README.es.md)
4. [Streaming y respuestas grandes](../../modules/m08/streaming-responses/README.es.md)
5. [Middleware y tiempo de solicitud](../../modules/m08/middleware/README.es.md)
6. [Medir el rendimiento](../../modules/m08/measuring-performance/README.es.md)
7. [Workers, concurrencia y límites](../../modules/m08/workers-and-concurrency/README.es.md)

## M09 · OpenAPI, contratos y versionado

1. [Cómo FastAPI genera OpenAPI](../../modules/m09/openapi-generation/README.es.md)
2. [Documentar operaciones](../../modules/m09/documenting-operations/README.es.md)
3. [Personalizar el documento OpenAPI](../../modules/m09/customizing-openapi/README.es.md)
4. [Revisar un cambio de contrato](../../modules/m09/contract-review/README.es.md)
5. [Estrategias de versionado de API](../../modules/m09/versioning-strategies/README.es.md)
6. [Deprecación y sunset](../../modules/m09/deprecation/README.es.md)
7. [GraphQL y WebSockets en resumen](../../modules/m09/graphql-and-websockets/README.es.md)

## M10 · Proyectos prácticos

1. [Inventory CRUD API](../../projects/inventory-crud-api/README.es.md) · Junior
2. [Validation & Error Contract](../../projects/validation-error-contract/README.es.md) · Junior
3. [Persistent Catalog with SQLite](../../projects/persistent-catalog-sqlite/README.es.md) · Junior
4. [Authenticated Inventory](../../projects/authenticated-inventory/README.es.md) · Semi-senior
5. [Migrations & Data Evolution](../../projects/migrations-data-evolution/README.es.md) · Semi-senior
6. [Tested Service Layer](../../projects/tested-service-layer/README.es.md) · Semi-senior
7. [Versioned Public Contract](../../projects/versioned-public-contract/README.es.md) · Senior
8. [Production Readiness Review](../../projects/production-readiness-review/README.es.md) · Senior

## M11 · Referencia de FastAPI

1. [Parámetros de path operations](../../reference/path-operation-parameters/README.es.md)
2. [Opciones de campos de Pydantic](../../reference/pydantic-field-options/README.es.md)
3. [Patrones de dependencias](../../reference/dependency-patterns/README.es.md)
4. [Clases de respuesta](../../reference/response-classes/README.es.md)
5. [Códigos de estado y helpers](../../reference/status-helpers/README.es.md)
6. [Excepciones y manejadores](../../reference/exceptions-and-handlers/README.es.md)
7. [Utilidades de seguridad](../../reference/security-utilities/README.es.md)
8. [Opciones de aplicación y router](../../reference/app-and-router-options/README.es.md)
9. [Middleware](../../reference/middleware/README.es.md)
10. [Utilidades de prueba](../../reference/testing-utilities/README.es.md)
11. [Patrones de SQLAlchemy](../../reference/sqlalchemy-patterns/README.es.md)
12. [Opciones de uvicorn](../../reference/uvicorn-options/README.es.md)

## M12 · Práctica y entrevistas técnicas

1. [Quiz Junior](../../quizzes/junior/README.es.md)
2. [Quiz Mid-level](../../quizzes/mid/README.es.md)
3. [Quiz Senior](../../quizzes/senior/README.es.md)
4. [Desafíos](../../challenges/README.es.md)
5. [Preguntas de entrevista técnica](../../interviews/questions/README.es.md)
6. [Simulacro de entrevista Junior](../../interviews/mocks/junior/README.es.md)
7. [Simulacro de entrevista Mid-level](../../interviews/mocks/mid/README.es.md)
8. [Simulacro de entrevista Senior](../../interviews/mocks/senior/README.es.md)

## Proyecto

- [Roadmap](../roadmap.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)
