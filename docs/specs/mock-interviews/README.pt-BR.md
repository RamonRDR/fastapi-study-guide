# Sprint 16 · Entrevistas simuladas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as três entrevistas simuladas do M12 (nove documentos Markdown), publicadas sob o contrato de currículo 0.1.0: Junior, 30 minutos; Mid-level, 45; e Senior, 60. Cada uma tem uma apresentação, perguntas técnicas do banco, uma revisão de código, uma tarefa de projeto e as perguntas da pessoa candidata, com cronograma e critérios. `interviews/mocks/catalog.json` é a única fonte. Não há dependência nova. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas e os pré-requisitos não mudam. Não resta nenhuma entrada planejada, então o status do guia no manifesto agora é `published`; isso trata do conteúdo e não é uma release. O inglês é canônico; PT-BR e ES compartilham partes, tempos, critérios e código.

## Escopo da evidência

O comando `python -m scripts.interview_pages` exige que as páginas sejam iguais ao resultado dos catálogos, que o tempo das partes seja o tempo do mock e que as perguntas sejam do seu nível. O comando `python -m scripts.assessment_smoke` também executa o código das três revisões, com dados fictícios, e prova os resultados errados que os critérios citam. Nenhum programa avalia as pessoas candidatas. Depois da 1.0.0, cada parte, exceto as perguntas técnicas, que o banco já responde, também tem uma resposta de exemplo na seção para quem entrevista. Um teste exige essas respostas nos três idiomas e fora das tarefas compartilhadas com a pessoa candidata; o verificador aceita um catálogo sem elas, porque a release 1.0.0 não as tem.

Não verificados: o texto das respostas de exemplo, que pessoas revisam e nenhum programa executa; os defeitos que os critérios explicam, mas o código não executa, que são a sessão compartilhada, a consulta bloqueante, a falta de limite e a perda de uma fatura; se os tempos são confortáveis com pessoas reais; e a relação entre os pontos e uma entrevista real.

## Critérios de aceite

- [x] AC-16.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-16.02 · Especificação trilíngue e escopo da evidência
- [x] AC-16.03 · Exatamente três mocks, 9 arquivos localizados
- [x] AC-16.04 · 30, 45 e 60 minutos, iguais à soma das partes
- [x] AC-16.05 · Perguntas do banco com o nível de cada mock
- [x] AC-16.06 · 106 IDs, caminhos e dependências preservados; nenhuma entrada planejada
- [x] AC-16.07 · Critérios separados das tarefas compartilhadas com a pessoa candidata
- [x] AC-16.08 · Avaliação humana, sem programa ou IA que dê nota
- [x] AC-16.09 · Defeitos do código revisado executados e testes negativos
- [x] AC-16.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-16.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-16.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #18 (HEAD `000430e`) passou nos checks obrigatórios (run 51185829544, tentativa 1), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `211588b9790a5e4eee51541c0ffa5005cad4b45a` (tree `cc479aaf7fbdf770ef6c75afc83da0d9bb1f7c26`). O CI pós-merge passou (run 51188356204, tentativa 1).
