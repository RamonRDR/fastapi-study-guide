# Sprint 05 · Dependências e estrutura da aplicação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as sete lições do M03 (21 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m03`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. Os dados da prática ficam só na memória, e as configurações usam só os pacotes instalados. Nenhuma dependência muda. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 74 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. A variável de ambiente da lição de configurações e as mensagens de inicialização e encerramento foram conferidas à mão só no Linux.

## Critérios de aceite

- [x] AC-05.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-05.02 · Especificação trilíngue e escopo da evidência
- [x] AC-05.03 · Exatamente sete lições do M03, 21 arquivos localizados
- [x] AC-05.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-05.05 · 106 IDs, caminhos e dependências preservados; 74 entradas planejadas
- [x] AC-05.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-05.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-05.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-05.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-05.10 · Seis checks obrigatórios aprovados com logs reais
- [x] AC-05.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-05.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #6 (HEAD `7b85e89`) passou nos seis checks obrigatórios (run 51053235585, tentativa 4), no Codex Review do HEAD exato depois de dois achados corrigidos e na auditoria separada. Foi mergeado por squash com autorização explícita como `5f7fec373bd141358653943ef1c39db374d62247` (tree `596fc8c664a09c9ed664e416f74b2d3078b1b523`). O CI pós-merge passou (run 51121330506, tentativa 2).
