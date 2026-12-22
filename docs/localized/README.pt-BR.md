# FastAPI Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estude. Entenda. Pratique.**

Um guia gratuito, independente e trilíngue de FastAPI do Ramon Rodriguez Learning Hub: path operations e roteamento, modelos e validação com Pydantic, injeção de dependências, erros e respostas, persistência com SQLAlchemy e Alembic, autenticação e autorização, noções de testes, trabalho assíncrono e contratos OpenAPI. A prática constrói uma API de estoque local, na sua própria máquina, ligada a `127.0.0.1`, com SQLite e dados fictícios.

Status: em desenvolvimento. Ainda sem release; os 13 módulos, M00 a M12, estão publicados.

## Comece aqui: M00 · Primeiros passos e ambiente

1. [O que é o FastAPI](../../modules/m00/what-is-fastapi/README.pt-BR.md)
2. [Python, ambientes virtuais e dependências fixadas](../../modules/m00/python-environment/README.pt-BR.md)
3. [ASGI e o servidor Uvicorn](../../modules/m00/asgi-and-uvicorn/README.pt-BR.md)
4. [Sua primeira aplicação FastAPI](../../modules/m00/first-application/README.pt-BR.md)
5. [Documentação interativa: Swagger UI e ReDoc](../../modules/m00/interactive-docs/README.pt-BR.md)
6. [Estrutura do projeto e o Inventory Service](../../modules/m00/project-layout/README.pt-BR.md)
7. [Recarga automática, logs e depuração](../../modules/m00/reload-and-debugging/README.pt-BR.md)
8. [Chamando sua API com curl e Python](../../modules/m00/calling-your-api/README.pt-BR.md)

## M01 · Path operations e roteamento

1. [Path operations e métodos HTTP](../../modules/m01/path-operations/README.pt-BR.md)
2. [Parâmetros de path e conversão de tipos](../../modules/m01/path-parameters/README.pt-BR.md)
3. [Parâmetros de query, valores padrão e opcionais](../../modules/m01/query-parameters/README.pt-BR.md)
4. [Validando parâmetros com Path e Query](../../modules/m01/parameter-validation/README.pt-BR.md)
5. [Recebendo um corpo de requisição](../../modules/m01/request-body-basics/README.pt-BR.md)
6. [Escolhendo status codes](../../modules/m01/status-codes/README.pt-BR.md)
7. [Lendo headers e cookies](../../modules/m01/headers-and-cookies/README.pt-BR.md)
8. [Ordem de rotas, conflitos e semântica dos métodos](../../modules/m01/route-order-and-methods/README.pt-BR.md)

## M02 · Modelos Pydantic e validação

1. [Modelos do Pydantic v2](../../modules/m02/pydantic-basics/README.pt-BR.md)
2. [Tipos de campo e restrições](../../modules/m02/field-types-and-constraints/README.pt-BR.md)
3. [Modelos aninhados e coleções](../../modules/m02/nested-models/README.pt-BR.md)
4. [Validadores de campo e de modelo](../../modules/m02/validators/README.pt-BR.md)
5. [Modelos separados de entrada e saída](../../modules/m02/input-output-models/README.pt-BR.md)
6. [Filtrando a saída com response_model](../../modules/m02/response-model/README.pt-BR.md)
7. [Lendo erros de validação (422)](../../modules/m02/validation-errors/README.pt-BR.md)
8. [Serialização, aliases e modo JSON](../../modules/m02/serialization/README.pt-BR.md)
9. [Atualizações parciais com PATCH](../../modules/m02/partial-updates/README.pt-BR.md)

## M03 · Dependências e estrutura da aplicação

1. [Injeção de dependências com Depends](../../modules/m03/dependency-injection/README.pt-BR.md)
2. [Dependências de classe e dependências com yield](../../modules/m03/class-and-yield-dependencies/README.pt-BR.md)
3. [Subdependências, cache e aliases com Annotated](../../modules/m03/sub-dependencies/README.pt-BR.md)
4. [Organizando com APIRouter](../../modules/m03/routers/README.pt-BR.md)
5. [Configurações e variáveis de ambiente](../../modules/m03/settings/README.pt-BR.md)
6. [Lifespan: inicialização e encerramento](../../modules/m03/lifespan/README.pt-BR.md)
7. [Separando rotas, serviços e repositórios](../../modules/m03/service-layer/README.pt-BR.md)

## M04 · Erros e respostas

1. [Lançando HTTPException](../../modules/m04/http-exception/README.pt-BR.md)
2. [Handlers de exceção personalizados](../../modules/m04/exception-handlers/README.pt-BR.md)
3. [Um contrato de erro consistente](../../modules/m04/error-contract/README.pt-BR.md)
4. [Classes de resposta e media types](../../modules/m04/response-classes/README.pt-BR.md)
5. [Headers de resposta e Location](../../modules/m04/response-headers/README.pt-BR.md)
6. [Paginação, filtros e ordenação](../../modules/m04/pagination/README.pt-BR.md)
7. [Respostas vazias e condicionais](../../modules/m04/conditional-responses/README.pt-BR.md)

## M05 · Persistência, ORM e migrations

1. [SQLite e SQLAlchemy 2.x](../../modules/m05/sqlite-and-sqlalchemy/README.pt-BR.md)
2. [Modelos ORM declarativos](../../modules/m05/orm-models/README.pt-BR.md)
3. [Uma sessão por requisição](../../modules/m05/session-per-request/README.pt-BR.md)
4. [CRUD com select, insert, update e delete](../../modules/m05/crud-statements/README.pt-BR.md)
5. [Relacionamentos e estratégias de carregamento](../../modules/m05/relationships/README.pt-BR.md)
6. [Transações, constraints e erros de integridade](../../modules/m05/transactions-and-integrity/README.pt-BR.md)
7. [De objetos ORM a modelos de resposta](../../modules/m05/orm-to-response-models/README.pt-BR.md)
8. [Migrations com Alembic](../../modules/m05/alembic-migrations/README.pt-BR.md)
9. [Evoluindo dados com segurança](../../modules/m05/data-evolution/README.pt-BR.md)

## M06 · Autenticação, autorização e segurança

1. [Fundamentos de segurança para APIs](../../modules/m06/security-fundamentals/README.pt-BR.md)
2. [Hash de senhas](../../modules/m06/password-hashing/README.pt-BR.md)
3. [O fluxo OAuth2 password](../../modules/m06/oauth2-password-flow/README.pt-BR.md)
4. [Emitindo e validando tokens](../../modules/m06/tokens/README.pt-BR.md)
5. [A dependência do usuário atual](../../modules/m06/current-user/README.pt-BR.md)
6. [Scopes e autorização por papéis](../../modules/m06/scopes-and-roles/README.pt-BR.md)
7. [API keys e headers de segurança](../../modules/m06/api-keys-and-security-headers/README.pt-BR.md)
8. [Configuração de CORS](../../modules/m06/cors/README.pt-BR.md)
9. [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

## M07 · Testes de aplicações FastAPI

1. [Uma estratégia de testes para APIs](../../modules/m07/testing-strategy/README.pt-BR.md)
2. [Testando com TestClient](../../modules/m07/test-client/README.pt-BR.md)
3. [Sobrescrita de dependências](../../modules/m07/dependency-overrides/README.pt-BR.md)
4. [Testando com um banco isolado](../../modules/m07/database-tests/README.pt-BR.md)
5. [Testando autenticação e autorização](../../modules/m07/testing-auth/README.pt-BR.md)
6. [Fixtures, factories e dados fictícios](../../modules/m07/fixtures-and-factories/README.pt-BR.md)
7. [Testes de contrato e de regressão](../../modules/m07/contract-regression-tests/README.pt-BR.md)

## M08 · Async, tarefas em segundo plano e desempenho

1. [Path operations síncronas ou assíncronas](../../modules/m08/sync-vs-async/README.pt-BR.md)
2. [O event loop e chamadas bloqueantes](../../modules/m08/event-loop-and-blocking/README.pt-BR.md)
3. [Tarefas em segundo plano](../../modules/m08/background-tasks/README.pt-BR.md)
4. [Streaming e respostas grandes](../../modules/m08/streaming-responses/README.pt-BR.md)
5. [Middleware e tempo de requisição](../../modules/m08/middleware/README.pt-BR.md)
6. [Medindo desempenho](../../modules/m08/measuring-performance/README.pt-BR.md)
7. [Workers, concorrência e limites](../../modules/m08/workers-and-concurrency/README.pt-BR.md)

## M09 · OpenAPI, contratos e versionamento

1. [Como o FastAPI gera o OpenAPI](../../modules/m09/openapi-generation/README.pt-BR.md)
2. [Documentando operações](../../modules/m09/documenting-operations/README.pt-BR.md)
3. [Personalizando o documento OpenAPI](../../modules/m09/customizing-openapi/README.pt-BR.md)
4. [Revisando uma mudança de contrato](../../modules/m09/contract-review/README.pt-BR.md)
5. [Estratégias de versionamento de API](../../modules/m09/versioning-strategies/README.pt-BR.md)
6. [Depreciação e sunset](../../modules/m09/deprecation/README.pt-BR.md)
7. [GraphQL e WebSockets em resumo](../../modules/m09/graphql-and-websockets/README.pt-BR.md)

## M10 · Projetos práticos

1. [Inventory CRUD API](../../projects/inventory-crud-api/README.pt-BR.md) · Júnior
2. [Validation & Error Contract](../../projects/validation-error-contract/README.pt-BR.md) · Júnior
3. [Persistent Catalog with SQLite](../../projects/persistent-catalog-sqlite/README.pt-BR.md) · Júnior
4. [Authenticated Inventory](../../projects/authenticated-inventory/README.pt-BR.md) · Pleno
5. [Migrations & Data Evolution](../../projects/migrations-data-evolution/README.pt-BR.md) · Pleno
6. [Tested Service Layer](../../projects/tested-service-layer/README.pt-BR.md) · Pleno
7. [Versioned Public Contract](../../projects/versioned-public-contract/README.pt-BR.md) · Sênior
8. [Production Readiness Review](../../projects/production-readiness-review/README.pt-BR.md) · Sênior

## M11 · Referência do FastAPI

1. [Parâmetros de path operations](../../reference/path-operation-parameters/README.pt-BR.md)
2. [Opções de campos do Pydantic](../../reference/pydantic-field-options/README.pt-BR.md)
3. [Padrões de dependências](../../reference/dependency-patterns/README.pt-BR.md)
4. [Classes de resposta](../../reference/response-classes/README.pt-BR.md)
5. [Status codes e helpers](../../reference/status-helpers/README.pt-BR.md)
6. [Exceções e handlers](../../reference/exceptions-and-handlers/README.pt-BR.md)
7. [Utilitários de segurança](../../reference/security-utilities/README.pt-BR.md)
8. [Opções de aplicação e router](../../reference/app-and-router-options/README.pt-BR.md)
9. [Middleware](../../reference/middleware/README.pt-BR.md)
10. [Utilitários de teste](../../reference/testing-utilities/README.pt-BR.md)
11. [Padrões do SQLAlchemy](../../reference/sqlalchemy-patterns/README.pt-BR.md)
12. [Opções do uvicorn](../../reference/uvicorn-options/README.pt-BR.md)

## M12 · Prática e entrevistas técnicas

1. [Quiz Junior](../../quizzes/junior/README.pt-BR.md)
2. [Quiz Mid-level](../../quizzes/mid/README.pt-BR.md)
3. [Quiz Senior](../../quizzes/senior/README.pt-BR.md)
4. [Desafios](../../challenges/README.pt-BR.md)
5. [Perguntas de entrevista técnica](../../interviews/questions/README.pt-BR.md)
6. [Simulado de entrevista Junior](../../interviews/mocks/junior/README.pt-BR.md)
7. [Simulado de entrevista Mid-level](../../interviews/mocks/mid/README.pt-BR.md)
8. [Simulado de entrevista Senior](../../interviews/mocks/senior/README.pt-BR.md)

## Projeto

- [Roadmap](../roadmap.pt-BR.md)
- [Especificação](../specs/project-foundation/specification.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)
