# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, pública, MIT, ID do guia `fastapi-study-guide`, etapa 06 da trilha Junior Python Backend. Quem estuda consegue criar e rodar uma aplicação FastAPI localmente; declarar path operations, parâmetros e status codes; modelar requisições e respostas com Pydantic v2 e tratar erros de validação; organizar uma aplicação com dependências, routers, settings e lifespan; devolver erros, paginação e cabeçalhos consistentes; persistir dados com SQLAlchemy 2.x e SQLite e evoluí-los com migrations do Alembic; aplicar com segurança hash de senha, o fluxo OAuth2 password, escopos e CORS; testar endpoints com `TestClient` e override de dependências; escolher entre código síncrono e assíncrono e usar tarefas em segundo plano; e personalizar, revisar e versionar o contrato OpenAPI. Evidência para a trilha: uma API CRUD de estoque com regras de negócio, contratos e persistência, com segurança e testes básicos desde o início. A prática constrói o Inventory Service com a stack FastAPI fixada em `127.0.0.1`, com SQLite e dados fictícios. Docker, deploy e testes avançados ficam com os guias próprios; GraphQL e WebSockets são comparados brevemente, não ensinados a fundo. Sem APIs públicas de terceiros na prática ou no CI, credenciais reais, código de quem estuda no servidor, correção ou entrevistador por IA, serviço pago, Docker ou PostgreSQL obrigatórios, ou alterações nos guias existentes.

Arquitetura: o Markdown localizado é a fonte de estudo; um manifesto estruturado (Sprint 01D) descreve IDs estáveis `mNN.semantic-slug`, ordem, objetivos e pré-requisitos sob contratos preliminares. O Inventory Service, o catálogo canônico de referência (cerca de 100 entradas lógicas em 12 categorias), os bancos de avaliação, os schemas e os validadores evoluem nas próprias sprints. Os desafios são conferidos por testes fixos com `TestClient` que comparam status, cabeçalhos escolhidos e corpos JSON. As dependências seguem o ADR-0003: pins exatos, lock com hashes e um job dedicado no CI. Consumidor confiável e independente, versões exatas e lock externo na Sprint 17; rejeitar caminhos inseguros, conteúdo ausente/extra/modificado, chaves JSON duplicadas, symlinks/submódulos, versões não suportadas, IDs inválidos e referências quebradas. Nunca executar código do snapshot; preparar, validar e ativar só pins aprovados; manter o pin anterior e testar o rollback. Marcar a compatibilidade não verificada e distinguir as evidências por versão do Python, versão de pacote e sistema.

Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2), 3 mocks (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. 75 registros de avaliação mais 8 projetos; idiomas e variantes de plataforma não multiplicam a contagem. Dificuldade e senioridade recomendada são distintas.

## Currículo planejado

- M00 Primeiros passos e ambiente: 8
- M01 Path operations e roteamento: 8
- M02 Modelos Pydantic e validação: 9
- M03 Dependências e estrutura da aplicação: 7
- M04 Erros e respostas: 7
- M05 Persistência, ORM e migrations: 9
- M06 Autenticação, autorização e segurança: 9
- M07 Testes de aplicações FastAPI: 7
- M08 Async, tarefas em segundo plano e desempenho: 7
- M09 OpenAPI, contratos e versionamento: 7
- M10 Projetos práticos: 8
- M11 Referência do FastAPI: 12
- M12 Prática e entrevistas técnicas: 8

Total: 106 entradas planejadas (78 lições, 8 projetos, 12 categorias de referência, 8 capítulos de avaliação), não concluídas.

## Projetos práticos

- Junior: Inventory CRUD API
- Junior: Validation & Error Contract
- Junior: Persistent Catalog with SQLite
- Mid-level: Authenticated Inventory
- Mid-level: Migrations & Data Evolution
- Mid-level: Tested Service Layer
- Senior: Versioned Public Contract
- Senior: Production Readiness Review

Todos os projetos usam o Inventory Service e dados fictícios, e exigem instruções, resultados esperados, validação e rubrica. O projeto de revisão Senior avalia a prontidão sem deploy real.
