# Sprint 04 · Modelos Pydantic e validação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M02 (27 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m02`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. Os dados da prática ficam só na memória. Nenhuma dependência muda. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 81 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam.

## Critérios de aceite

- [x] AC-04.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-04.02 · Especificação trilíngue e escopo da evidência
- [x] AC-04.03 · Exatamente nove lições do M02, 27 arquivos localizados
- [x] AC-04.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-04.05 · 106 IDs, caminhos e dependências preservados; 81 entradas planejadas
- [x] AC-04.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-04.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-04.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-04.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-04.10 · Seis checks obrigatórios aprovados com logs reais
- [x] AC-04.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-04.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #5 (HEAD `1cdeda3`) passou nos seis checks obrigatórios (run 51033852982, tentativa 2), no Codex Review do HEAD exato depois de dois achados corrigidos e na auditoria separada. Foi mergeado por squash com autorização explícita como `18a43f3326133ef1ed57f60e984bb4df665f8b11` (tree `c40456bdcf24a9160f25dff038c396fc6c040270`). O CI pós-merge passou (run 51037981781, tentativa 4).
