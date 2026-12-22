# Sprint 09 · Testes de aplicações FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M07 (21 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m07`: `examples` com o código mostrado em cada lição, `start` para quem estuda e `solution` de referência. httpx2, exigido pelo `TestClient` instalado, e pytest são as únicas dependências diretas novas. Os validadores e os testes unitários deste repositório continuam só com a biblioteca padrão. `start/main.py` tem um erro plantado de propósito, corrigido em `solution`. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 42 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` executa cada comando de teste publicado e compara a saída e o código de saída. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. Este módulo tem comandos de teste em vez de comandos de servidor e requisições. O tempo e o alinhamento que o pytest imprime não são comparados.

## Critérios de aceite

- [x] AC-09.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-09.02 · Especificação trilíngue e escopo da evidência
- [x] AC-09.03 · Exatamente sete lições do M07, 21 arquivos localizados
- [x] AC-09.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-09.05 · 106 IDs, caminhos e dependências preservados; 42 entradas planejadas
- [x] AC-09.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-09.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-09.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-09.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-09.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-09.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-09.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #11 (HEAD `ce83d27`) passou nos checks obrigatórios (run 51164057779, tentativa 1), no Codex Review do HEAD exato depois de dois achados corrigidos e na auditoria separada. Foi mergeado por squash com autorização explícita como `0dc1dd4fc39e3e484e0b750ef236f2b84f2c4f7a` (tree `34dde8f75ec15870e96fb2c99d04155e3626c97a`). O CI pós-merge passou (run 51167052594, tentativa 1).
