# Sprint 06 · Erros e respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M04 (21 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m04`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. Os dados da prática ficam só na memória. Nenhuma dependência muda. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 67 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam.

## Critérios de aceite

- [x] AC-06.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-06.02 · Especificação trilíngue e escopo da evidência
- [x] AC-06.03 · Exatamente sete lições do M04, 21 arquivos localizados
- [x] AC-06.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-06.05 · 106 IDs, caminhos e dependências preservados; 67 entradas planejadas
- [x] AC-06.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-06.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-06.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-06.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-06.10 · Seis checks obrigatórios aprovados com logs reais
- [x] AC-06.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-06.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #7 (HEAD `3bf4391`) passou nos checks obrigatórios (run 51126346596, tentativa 3), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `c6a541d91ab4999412d45a6385cc341361860063` (tree `351af15cf5b6cfd2ccb63597495b89115124ae88`). O CI pós-merge desse commit passou no Ubuntu e no Windows (run 51139900512); o último job de macOS ainda esperava um runner do GitHub quando isto foi registrado. O commit seguinte da `main`, `f687ede`, passou nos quatro checks obrigatórios (run 51152745350, tentativa 1).
