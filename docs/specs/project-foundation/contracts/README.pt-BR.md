# Contratos preliminares da fundação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.1.0, aceito com o squash autorizado da Sprint 01D. Nenhuma integração está ativa.

## 1. Manifesto do currículo

O inventário planejado canônico é o [manifesto](../../../../curriculum/manifest.json), conferido contra o [schema](../../../../schemas/curriculum-manifest.schema.json). Ele tem 13 módulos (M00–M12) e 106 entradas: 78 lições (M00–M09), 8 projetos (M10), 12 categorias de referência (M11) e 8 entradas de avaliação (M12).

- Os IDs das entradas são estáveis e seguem `mNN.semantic-slug`. Eles não dependem dos títulos traduzidos, e mudar um deles exige uma migração revisada.
- As ordens começam em 1, e a ordem das entradas é a ordem de navegação. Dentro de um módulo de lições, cada lição depende da anterior, e a primeira lição indica o pré-requisito de outro módulo.
- Os pré-requisitos só apontam para módulos e entradas anteriores, então não há como existir ciclo.
- Títulos e objetivos existem em en, pt-BR e es, com o mesmo número de objetivos em cada idioma.
- Dificuldade (foundational, intermediate, advanced, mixed) e senioridade recomendada (junior, mid-level, senior, all) são campos separados.
- O status do guia é planned quando nenhuma entrada está publicada, in-progress quando algumas estão e published quando todas estão. Os caminhos planejados ficam reservados e ainda não podem existir. Uma entrada publicada precisa dos seus três arquivos versionados e não vazios, e uma lição ou um projeto publicado também precisa da estrutura controlada do seu tipo, que o validador exige.

## 2. Localização

Uma entrada semântica tem três caminhos reservados; idiomas e variantes de plataforma não multiplicam a contagem. Os caminhos são caminhos POSIX relativos e canônicos. Colisões sem diferenciar maiúsculas, conflitos entre arquivo e diretório e nomes de dispositivo reservados do Windows são rejeitados. Arquivos públicos nunca têm links privados do Drive.

## 3. Referência do FastAPI

12 categorias de referência com um orçamento de planejamento de 100 entradas lógicas: parâmetros de path operations 10, opções de campos do Pydantic 10, padrões de dependências 8, classes de resposta 8, status codes e helpers 8, exceções e handlers 8, utilitários de segurança 9, opções de aplicação e router 9, middleware 6, utilitários de teste 8, padrões do SQLAlchemy 8 e opções do uvicorn 8. Desde a Sprint 13, `reference/catalog.json` é a fonte canônica, e as páginas são geradas dele. Cada entrada tem um ID estável no formato `category.semantic-slug`, um nome, uma assinatura, uma lição relacionada, um exemplo executável e a finalidade nos três idiomas; `object` nomeia o que a assinatura descreve, `options` guarda os valores esperados de um comando do uvicorn, e `onlyHere` marca uma entrada que nenhuma lição ensina.

## 4. Avaliação

O inventário Standard tem quizzes 12/12/12, desafios 4/4/4, perguntas técnicas 8/8/8, projetos 3/3/2 e mocks 1/1/1 de 30/45/60 minutos, na ordem Junior/Mid-level/Senior. São 75 registros de avaliação mais oito projetos, separados das oito entradas de navegação da avaliação. Desde a Sprint 14, `quizzes/bank.json` e `challenges/catalog.json` são as fontes canônicas, e as páginas são geradas deles. Os IDs são `quiz.semantic-slug` e `challenge.semantic-slug`; o nível, a dificuldade e a lição relacionada são campos separados. Uma questão tem quatro opções, uma resposta e, quando a resposta pode ser executada, a sua evidência em `check`. Um desafio tem cenários fixos que comparam status, headers selecionados e corpos JSON de uma aplicação que estende o Inventory Service. Desde a Sprint 15, `interviews/questions/bank.json` é a fonte das perguntas técnicas, com IDs no formato `question.semantic-slug`: cada uma tem uma resposta de exemplo, três critérios de 0 a 2 pontos e uma pergunta de continuação. Quem dá os pontos são pessoas; nenhum campo guarda uma nota automática. Desde a Sprint 16, `interviews/mocks/catalog.json` é a fonte dos mocks, com IDs no formato `mock.level`: cinco partes com minutos, uma tarefa e critérios; as perguntas técnicas são referências ao banco, e o código para revisar tem a evidência dos seus defeitos em `check`.

## 5. Inventory Service

O [serviço](../../../../inventory-service/app/main.py) 0.1.0 usa a stack FastAPI fixada e o [conjunto de dados fictício](../../../../inventory-service/data/inventory.json) 0.1.0, com os mesmos produtos da Inventory Practice API do HTTP & API Study Guide. Ele escuta só em `127.0.0.1` (porta padrão 8000, `--port` para mudar) e não tem opção para escutar em outras interfaces. O conjunto de dados é validado na inicialização e nada é gravado.

- `GET /health` retorna `{"status": "ok", "serviceVersion": "0.1.0"}`.
- `GET /products` retorna `items` e `total`.
- `GET /products/{sku}` retorna um produto. O SKU precisa seguir `^[A-Z]{3}-[0-9]{3}$`.
- Os erros usam `application/problem+json` com `type`, `title`, `status` e `detail`. Um SKU ou caminho desconhecido retorna `404`. Um SKU inválido retorna `422` com uma lista `errors` que tem só `loc` e `type`, porque as mensagens do Pydantic podem mudar entre versões. Outros métodos retornam `405` com um header `Allow` ordenado.
- `GET /openapi.json` retorna um OpenAPI 3.1 só com operações de leitura.

Os [casos fixos de contrato](../../../../tests/fixtures/inventory-service/contract-cases.json) são conferidos com o `urllib` contra o serviço em execução. Sprints futuras ampliam o contrato (escrita, persistência, paginação, autenticação, testes) com mudanças de versão revisadas. O `TestClient` instalado usa o `httpx2`, que entrou com aprovação própria no módulo de testes.

## 6. Compatibilidade

Python 3.12 com o lock com hashes (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4, SQLAlchemy 2.1.10, Alembic 1.20.1, PyJWT 2.15.1, pwdlib 0.4.2 com argon2-cffi 25.1.0, python-multipart 0.0.37, httpx2 2.18.1, pytest 9.2.0). O CI roda no Ubuntu e no Windows, e semanalmente no macOS; outras versões e plataformas continuam sem verificação até haver evidência.

## 7. Limites de execução

Só prática local, com dados fictícios e tokens de exemplo. Sem APIs de terceiros, credenciais reais, permissões de administrador, serviços pagos, Docker ou PostgreSQL obrigatórios, código de quem estuda rodando no servidor, simulador, correção ou entrevistador por IA. Os validadores do mantenedor usam só a biblioteca padrão do Python, e o avaliador de schema aceita um subconjunto documentado de palavras-chave e falha fechado nas desconhecidas.

## 8. Integração com o Learning Hub

Um consumidor independente e confiável, com contrato versionado e pin e lock exatos e aprovados. Ele rejeita IDs inválidos, chaves JSON duplicadas, caminhos inseguros, symlinks e submódulos, conteúdo faltando, sobrando ou alterado, versões não suportadas e referências quebradas. Ele nunca executa código do snapshot, mantém o último pin aceito e testa o rollback. Desde a Sprint 17, o [contrato de integração 1.0.0](../../learning-hub-foundation/integration-contract.pt-BR.md) define o lock e as verificações; ele não altera registro, outro guia, site ou release.

## Verificação

O CI adiciona o contrato do currículo ao `Repository Quality` e os casos de contrato do Inventory Service ao `FastAPI Smoke` em todos os runners. As fixtures negativas são mutações sintéticas, não currículo. Cada PR continua precisando de revisão no HEAD exato, auditoria separada, autorização explícita de squash e verificação pós-merge.
