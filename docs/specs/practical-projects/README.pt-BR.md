# Sprint 12 · Projetos práticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: os oito projetos práticos do M10 (24 documentos Markdown), publicados sob o contrato de currículo 0.1.0: três de nível Júnior, três Pleno e dois Sênior. Cada pasta em `projects/` tem `start` para quem estuda, `solution` como uma resposta possível e os mesmos testes fixos nas duas. Cada projeto traz um cenário, instruções, resultados esperados, validação e uma rubrica de 100 pontos para autoavaliação. Não há dependência nova. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 20 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, comandos e resultados esperados.

## Escopo da evidência

O comando `python -m scripts.project_smoke` roda os comandos de teste publicados e compara o resumo do pytest com `projects/cases.json`: em `start` os testes fixos precisam falhar, e em `solution` todos precisam passar. Os testes exigem os mesmos comandos e resultados nos três idiomas, os mesmos arquivos fixos nas duas pastas e rubricas que somam 100. No projeto sobre testes, os testes fixos colocam nove erros em uma cópia temporária da aplicação, um por vez, e exigem que os testes de quem estuda percebam cada um. O Markdown dos projetos nunca é executado.

Não verificados: os projetos de quem estuda; o plano escrito do contrato versionado e a revisão escrita do último projeto, avaliados com a rubrica; qualquer deploy real; e a qualidade do texto, que as verificações de estrutura não julgam.

## Critérios de aceite

- [ ] AC-12.01 · Encerramento da sprint anterior registrado e governança inalterada
- [ ] AC-12.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-12.03 · Exatamente oito projetos do M10, 24 arquivos localizados, nos níveis aprovados
- [ ] AC-12.04 · Estrutura controlada de projeto e navegação validadas
- [ ] AC-12.05 · 106 IDs, caminhos e dependências preservados; 20 entradas planejadas
- [ ] AC-12.06 · Comandos e resultados publicados correspondem aos casos fixos
- [ ] AC-12.07 · Testes fixos falham em start e passam em solution, com arquivos fixos idênticos
- [ ] AC-12.08 · Dados fictícios, sem credenciais reais e sem deploy real
- [ ] AC-12.09 · Testes negativos da estrutura de projeto e do smoke
- [ ] AC-12.10 · Checks obrigatórios aprovados com logs reais
- [ ] AC-12.11 · Codex Review no HEAD exato e auditoria separada
- [ ] AC-12.12 · Squash autorizado e encerramento pós-merge
