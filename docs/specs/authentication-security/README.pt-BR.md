# Sprint 08 · Autenticação, autorização e segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M06 (27 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m06`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. PyJWT, pwdlib, argon2-cffi e python-multipart são as únicas dependências diretas novas. Usuários, senhas e API keys são fictícios; as chaves de assinatura são aleatórias e existem só enquanto um servidor roda. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 49 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. Os access tokens mudam a cada login, então os casos mostram a palavra TOKEN no lugar deles. O CORS é conferido pelos headers, não em um navegador real.

## Critérios de aceite

- [x] AC-08.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-08.02 · Especificação trilíngue e escopo da evidência
- [x] AC-08.03 · Exatamente nove lições do M06, 27 arquivos localizados
- [x] AC-08.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-08.05 · 106 IDs, caminhos e dependências preservados; 49 entradas planejadas
- [x] AC-08.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [x] AC-08.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [x] AC-08.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [x] AC-08.09 · Testes negativos do smoke, do parser e da publicação
- [x] AC-08.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-08.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-08.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #10 (HEAD `e086ad6`) passou nos checks obrigatórios (run 51159336541, tentativa 1), no Codex Review do HEAD exato sem achados e na auditoria separada. Foi mergeado por squash com autorização explícita como `f7797d00d8627c6cb81cc5d4e7b01c55f224f83e` (tree `d48df043951b3176d26caceee7c7ff8f151f7adb`). O CI pós-merge passou (run 51162244980, tentativa 1).
