# Sprint 14 · Quizzes e desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: os três quizzes e os desafios do M12 (12 documentos Markdown), publicados sob o contrato de currículo 0.1.0: 36 questões, 12 por nível, e 12 desafios, quatro por nível, com `start.py` e `solution.py`. `quizzes/bank.json` e `challenges/catalog.json` são as únicas fontes. Não há dependência nova. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as quatro entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham questões, opções, respostas, código e casos.

## Escopo da evidência

O comando `python -m scripts.quiz` compara letras com o gabarito; nenhuma parte da correção usa IA. O comando `python -m scripts.assessment_smoke` executa a evidência de 31 respostas com as versões travadas e os 38 cenários dos desafios: todos precisam falhar com `start.py` e passar com `solution.py`. As páginas precisam ser iguais ao resultado dos catálogos.

Não verificados: a evidência de cinco respostas, sobre a ordem sem ORDER BY, o header `Sunset`, a perda de uma tarefa em segundo plano, a mudança de nome de uma coluna e um segredo vazado, que são explicadas, mas não executadas; o código dos alunos, que roda no computador deles sem isolamento; a ordem das listas em dois desafios, porque o conjunto de dados já está nessa ordem; e o efeito de vários workers.

## Critérios de aceite

- [x] AC-14.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-14.02 · Especificação trilíngue e escopo da evidência
- [x] AC-14.03 · Exatamente três quizzes e uma página de desafios, 12 arquivos localizados
- [x] AC-14.04 · 36 questões, 12 por nível, com uma resposta certa
- [x] AC-14.05 · 12 desafios, quatro por nível, com início e solução
- [x] AC-14.06 · 106 IDs, caminhos e dependências preservados; 4 entradas planejadas
- [x] AC-14.07 · Correção determinística, sem IA
- [x] AC-14.08 · Todos os cenários falham com start.py e passam com solution.py
- [x] AC-14.09 · Testes negativos dos catálogos, da correção e do verificador
- [x] AC-14.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-14.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-14.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #16 (HEAD `9119432`) passou nos checks obrigatórios (run 51181931794, tentativa 1), no Codex Review do HEAD exato depois de dois achados resolvidos e na auditoria separada. Foi mergeado por squash com autorização explícita como `6d7386b6abe35d279d03a19cd0eb136d3f710a20` (tree `e7da5a81959c133ca2111467a83f4f5860871c24`). O CI pós-merge passou (run 51182862291, tentativa 1).
