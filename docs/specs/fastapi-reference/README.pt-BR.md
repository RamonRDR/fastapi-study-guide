# Sprint 13 · Referência do FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as 12 categorias da referência do FastAPI do M11 (36 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, com as 100 entradas planejadas. `reference/catalog.json` é a única fonte: cada entrada tem uma finalidade, uma assinatura com as opções mais úteis, um exemplo e uma lição. Quando nenhuma lição ensina o item, a página diz que ele aparece só na referência e aponta a lição mais próxima. Não há dependência nova. O Inventory Service 0.1.0, seu conjunto de dados, os IDs das entradas, os pré-requisitos e as 8 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham entradas, sequência, assinaturas e código.

## Escopo da evidência

O comando `python -m scripts.reference_pages` gera as páginas de novo em memória e exige que os arquivos publicados sejam iguais. O comando `python -m scripts.reference_smoke` executa cada exemplo em Python com as versões travadas, confere se o objeto e as opções documentados existem e lê cada comando do uvicorn com o parser do próprio uvicorn, sem iniciar um servidor.

Não verificados: as opções de `pytest.raises` e `create_engine`, que aceitam qualquer nome e são confirmadas só pelos exemplos; o efeito das opções do uvicorn em um servidor em execução; as opções que as assinaturas deixam de fora; e a qualidade do texto, que as verificações de estrutura não julgam.

## Critérios de aceite

- [x] AC-13.01 · Encerramento da sprint anterior registrado e governança inalterada
- [x] AC-13.02 · Especificação trilíngue e escopo da evidência
- [x] AC-13.03 · Exatamente 12 categorias do M11, 36 arquivos localizados
- [x] AC-13.04 · 100 entradas, com o número aprovado em cada categoria
- [x] AC-13.05 · Páginas idênticas ao resultado do catálogo
- [x] AC-13.06 · 106 IDs, caminhos e dependências preservados; 8 entradas planejadas
- [x] AC-13.07 · Todo exemplo em Python executado e todo comando do uvicorn lido
- [x] AC-13.08 · Objetos e opções documentados existem nas versões travadas
- [x] AC-13.09 · Testes negativos do catálogo e do smoke
- [x] AC-13.10 · Checks obrigatórios aprovados com logs reais
- [x] AC-13.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-13.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #15 (HEAD `36d780b`) passou nos checks obrigatórios (run 51177978592, tentativa 1), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `9b31dafaea6c253cfc767c99befd5f6c29441bfa` (tree `f7066c81848923cfb5278604dcbcc0281337e4f1`). O CI pós-merge passou (run 51178841551, tentativa 1).
