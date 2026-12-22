# Sprint 07 · Persistência, ORM e migrations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as nove lições do M05 (27 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática em `inventory-service/steps/m05`: `examples` com o código mostrado em cada lição, `start` para quem estuda, `solution` de referência e `requests` com os corpos das requisições. Os dados da prática ficam em arquivos SQLite locais que o Git ignora; o smoke usa arquivos temporários. SQLAlchemy e Alembic são as únicas dependências diretas novas. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 58 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados.

## Escopo da evidência

Os casos fixos estão em `cases.json`. O comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, uma vez para o `urllib` e outra para o curl, envia as requisições publicadas na ordem e compara status, media type, headers selecionados e corpos exatos. Os testes exigem que os comandos, arquivos e respostas mostrados nos três idiomas sejam esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados: as respostas de quem estuda às atividades guiadas, exceto pela solução de referência; o Windows PowerShell além da regra documentada do `curl.exe`; e a qualidade do texto, que as verificações de estrutura não julgam. Os comandos de migration que gravam arquivos na pasta start foram conferidos à mão só no Linux.

## Critérios de aceite

- [ ] AC-07.01 · Encerramento da sprint anterior registrado e governança inalterada
- [ ] AC-07.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-07.03 · Exatamente nove lições do M05, 27 arquivos localizados
- [ ] AC-07.04 · Estrutura controlada de lição e navegação validadas
- [ ] AC-07.05 · 106 IDs, caminhos e dependências preservados; 58 entradas planejadas
- [ ] AC-07.06 · Comandos, código e respostas publicados correspondem aos casos fixos
- [ ] AC-07.07 · Pastas examples, start e solution separadas e coerentes com as lições
- [ ] AC-07.08 · Prática só em loopback, com dados fictícios e sem credenciais reais
- [ ] AC-07.09 · Testes negativos do smoke, do parser e da publicação
- [ ] AC-07.10 · Seis checks obrigatórios aprovados com logs reais
- [ ] AC-07.11 · Codex Review no HEAD exato e auditoria separada
- [ ] AC-07.12 · Squash autorizado e encerramento pós-merge
