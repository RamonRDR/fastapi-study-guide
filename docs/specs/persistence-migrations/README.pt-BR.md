# Sprint 07 · Persistência, ORM e migrations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M05 (27 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m05`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. Os dados da prática ficam em arquivos SQLite locais que o Git ignora; o smoke usa arquivos temporários. SQLAlchemy e Alembic são as únicas dependências diretas novas. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 58 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. Os comandos de migration que gravam arquivos na pasta start foram conferidos à mão só no Linux.

## Critérios de aceite

- [x] AC-07.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-07.02 · Especificação trilíngue e escopo da evidência
- [x] AC-07.03 · Exatamente nove lições do M05, 27 arquivos localizados
- [x] AC-07.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-07.05 · 106 IDs, caminhos e dependências preservados; 58 entradas planejadas
- [x] AC-07.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-07.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-07.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-07.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-07.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-07.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-07.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #8 (HEAD `9c985fb`) passou nos checks obrigatórios (run 51153298448, tentativa 1), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `97a3e76dd6b559ff79dc476c3ca8c9404e015558` (tree `3d4ca5501de4923d51b854eabcd67a9da99c1051`). O CI pós-merge passou (run 51155950368, tentativa 1).
