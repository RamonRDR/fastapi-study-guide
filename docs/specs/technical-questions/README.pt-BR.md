# Sprint 15 · Perguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: a página de perguntas de entrevista técnica do M12 (três documentos Markdown), publicada sob o contrato de currículo 0.1.0: 24 perguntas, oito por nível, cada uma com uma resposta de exemplo, três critérios, uma pergunta de continuação e uma lição. `interviews/questions/bank.json` é a única fonte. Não há dependência nova. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as três entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham perguntas, critérios e ordem.

## Escopo da evidência

O comando `python -m scripts.interview_pages` gera as páginas de novo em memória e exige que os arquivos publicados sejam iguais. O banco precisa ter o número aprovado de perguntas, todos os idiomas, três critérios por pergunta e lições publicadas. Nenhum programa avalia as respostas dos alunos.

Não verificados: o conteúdo técnico das respostas de exemplo, revisado por leitura e pelas lições, mas não executado; se duas pessoas dariam os mesmos pontos; e a relação entre os pontos e o resultado de uma entrevista real.

## Critérios de aceite

- [x] AC-15.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-15.02 · Especificação trilíngue e escopo da evidência
- [x] AC-15.03 · Exatamente uma página de perguntas, 3 arquivos localizados
- [x] AC-15.04 · 24 perguntas, 8 por nível
- [x] AC-15.05 · Resposta de exemplo, três critérios e uma continuação em cada pergunta
- [x] AC-15.06 · 106 IDs, caminhos e dependências preservados; 3 entradas planejadas
- [x] AC-15.07 · Perguntas separadas das respostas, para a prática
- [x] AC-15.08 · Autoavaliação humana, sem programa ou IA que dê nota
- [x] AC-15.09 · Testes negativos do banco
- [x] AC-15.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-15.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-15.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #17 (HEAD `7a45d7d`) passou nos checks obrigatórios (run 51183907490, tentativa 1), no Codex Review do HEAD exato sem achados e na auditoria separada. Foi mergeado por squash com autorização explícita como `d2702b1f68322549b74f11a9424d613d91553c8a` (tree `3d1e23badb567abfff2bacf93183910da25873eb`). O CI pós-merge passou (run 51184920671, tentativa 1).
