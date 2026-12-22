# Sprint 10 · Async, tarefas em segundo plano e desempenho

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M08 (21 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m08`: `examples` com o código mostrado em cada lição, `start` para quem estuda e `solution` de referência. Não há dependência nova. `start/main.py` dá respostas corretas, mas espera nos lugares errados de propósito; `solution` corrige isso. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 35 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. Os casos fixos comparam fatos que não dependem da velocidade da máquina, como o número de consultas; os números de latência de `measure.py` e o comportamento com vários workers não são comparados.

## Critérios de aceite

- [x] AC-10.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-10.02 · Especificação trilíngue e escopo da evidência
- [x] AC-10.03 · Exatamente sete lições do M08, 21 arquivos localizados
- [x] AC-10.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-10.05 · 106 IDs, caminhos e dependências preservados; 35 entradas planejadas
- [x] AC-10.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-10.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-10.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-10.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-10.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-10.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-10.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #12 (HEAD `fb1f8f4`) passou nos checks obrigatórios (run 51167827867, tentativa 1), no Codex Review do HEAD exato sem achados e na auditoria separada. Foi mergeado por squash com autorização explícita como `87553146daee9847009f48c3dc5ea2843caec3d7` (tree `d19c4b4bd1f791db8b334a81a4797f9898c8f299`). O CI pós-merge passou (run 51170005187, tentativa 1).
