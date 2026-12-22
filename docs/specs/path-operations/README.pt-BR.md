# Sprint 03 · Path operations e roteamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as oito lições do M01 (24 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m01`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. Os dados da prática ficam só na memória. Nenhuma dependência muda. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 90 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam.

## Critérios de aceite

- [x] AC-03.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-03.02 · Especificação trilíngue e escopo da evidência
- [x] AC-03.03 · Exatamente oito lições do M01, 24 arquivos localizados
- [x] AC-03.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-03.05 · 106 IDs, caminhos e dependências preservados; 90 entradas planejadas
- [x] AC-03.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-03.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-03.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-03.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-03.10 · Seis checks obrigatórios aprovados com logs reais
- [x] AC-03.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-03.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #4 (HEAD `83be6ad`) passou nos seis checks obrigatórios (run 50951944661, tentativa 1), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `b95bb35208c47dacf42fef5b180b7b67c253259b` (tree `1da4ebca39da2b8b6ef4aa7d22314be3804f0d20`). O CI pós-merge passou (run 51031775166, tentativa 1).
