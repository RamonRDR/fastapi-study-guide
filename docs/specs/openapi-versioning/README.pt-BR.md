# Sprint 11 · OpenAPI, contratos e versionamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M09 (21 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m09`: `examples` com o código mostrado em cada lição, `start` para quem estuda e `solution` de referência. Não há dependência nova. As datas de obsolescência e de remoção são fictícias. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 28 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. WebSockets são conferidos com o `TestClient`, não pelo uvicorn, e GraphQL é explicado sem exemplo executável.

## Critérios de aceite

- [x] AC-11.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-11.02 · Especificação trilíngue e escopo da evidência
- [x] AC-11.03 · Exatamente sete lições do M09, 21 arquivos localizados
- [x] AC-11.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-11.05 · 106 IDs, caminhos e dependências preservados; 28 entradas planejadas
- [x] AC-11.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-11.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-11.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-11.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-11.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-11.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-11.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #13 (HEAD `b090876`) passou nos checks obrigatórios (run 51171650231, tentativa 1), no Codex Review do HEAD exato depois de dois achados corrigidos e na auditoria separada. Foi mergeado por squash com autorização explícita como `4622ec27d7a3b7c6e57fb91a7c0191c7e676cd86` (tree `9f5bb629ac4a56989851df11a01be3359a48976c`). O CI pós-merge passou (run 51172709693, tentativa 1).
