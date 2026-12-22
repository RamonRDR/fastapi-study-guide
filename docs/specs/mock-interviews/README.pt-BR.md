# Sprint 16 · Entrevistas simuladas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as três entrevistas simuladas do M12 (nove documentos Markdown), publicadas sob o contrato de currículo 0.1.0: Junior, 30 minutos; Mid-level, 45; e Senior, 60. Cada uma tem uma apresentação, perguntas técnicas do banco, uma revisão de código, uma tarefa de projeto e as perguntas da pessoa candidata, com cronograma e critérios. `interviews/mocks/catalog.json` é a única fonte. Não há dependência nova. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas e os pré-requisitos não mudam. Não resta nenhuma entrada planejada, então o status do guia no manifesto agora é `published`; isso trata do conteúdo e não é uma release. O inglês é canônico; PT-BR e ES compartilham partes, tempos, critérios e código.

## Escopo da evidência

O comando `python -m scripts.interview_pages` exige que as páginas sejam iguais ao resultado dos catálogos, que o tempo das partes seja o tempo do mock e que as perguntas sejam do seu nível. O comando `python -m scripts.assessment_smoke` também executa o código das três revisões, com dados fictícios, e prova os resultados errados que os critérios citam. Nenhum programa avalia as pessoas candidatas.

Não verificados: os defeitos que os critérios explicam, mas o código não executa, que são a sessão compartilhada, a consulta bloqueante, a falta de limite e a perda de uma fatura; se os tempos são confortáveis com pessoas reais; e a relação entre os pontos e uma entrevista real.

## Critérios de aceite

- [ ] AC-16.01 · Encerramento da sprint anterior registrado e governança inalterada
- [ ] AC-16.02 · Especificação trilíngue e escopo da evidência
- [ ] AC-16.03 · Exatamente três mocks, 9 arquivos localizados
- [ ] AC-16.04 · 30, 45 e 60 minutos, iguais à soma das partes
- [ ] AC-16.05 · Perguntas do banco com o nível de cada mock
- [ ] AC-16.06 · 106 IDs, caminhos e dependências preservados; nenhuma entrada planejada
- [ ] AC-16.07 · Critérios separados das tarefas compartilhadas com a pessoa candidata
- [ ] AC-16.08 · Avaliação humana, sem programa ou IA que dê nota
- [ ] AC-16.09 · Defeitos do código revisado executados e testes negativos
- [ ] AC-16.10 · Checks obrigatórios aprovados com logs reais
- [ ] AC-16.11 · Codex Review no HEAD exato e auditoria separada
- [ ] AC-16.12 · Squash autorizado e encerramento pós-merge
