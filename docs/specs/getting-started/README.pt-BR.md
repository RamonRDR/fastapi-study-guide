# Sprint 02 · Primeiros passos e ambiente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as oito lições do M00 (24 documentos Markdown), publicadas sob o contrato de currículo 0.1.0, e a prática do M00 em `inventory-service/steps/m00`, com uma pasta `start` para quem estuda e uma pasta `solution` de referência. O Inventory Service 0.1.0, seu conjunto de dados, o lock de dependências, os IDs das entradas, os pré-requisitos e as 98 entradas planejadas restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência, código e resultados esperados. O status do guia é in-progress enquanto só algumas entradas estiverem publicadas.

## Escopo da evidência

O smoke do M00 inicia cada comando de servidor publicado em `127.0.0.1`, com uma porta efêmera, e envia as requisições publicadas com `urllib` e curl. Ele compara status, media type e corpos exatos, exceto nas páginas de documentação e no documento OpenAPI, em que compara só status e media type. Também executa o cliente Python publicado e confere a linha de log e o erro do exemplo de depuração. Os testes exigem que comandos, código e resultados mostrados nos três idiomas correspondam a esses casos e arquivos. O Markdown das lições nunca é executado.

Não verificados no CI: os instaladores, os scripts de ativação, as páginas do navegador que dependem de arquivos externos e a recarga automática, conferida à mão só no Linux. As verificações de estrutura não julgam a qualidade do texto.

## Critérios de aceite

- [x] AC-02.01 · Encerramento da Sprint 01 registrado e governança inalterada
- [x] AC-02.02 · Especificação trilíngue e escopo da evidência
- [x] AC-02.03 · Exatamente oito lições do M00, 24 arquivos localizados
- [x] AC-02.04 · Estrutura controlada de lição e navegação validadas
- [x] AC-02.05 · 106 IDs, caminhos e dependências preservados; 98 entradas planejadas
- [x] AC-02.06 · Comandos, código e resultados publicados correspondem às verificações fixas
- [x] AC-02.07 · Pastas start e solution separadas e coerentes com as lições
- [x] AC-02.08 · Prática só em loopback, com dados fictícios e sem credenciais
- [x] AC-02.09 · Testes negativos de publicação e de estrutura de lição
- [x] AC-02.10 · Seis checks obrigatórios aprovados com logs reais
- [x] AC-02.11 · Codex Review no HEAD exato e auditoria separada
- [x] AC-02.12 · Squash autorizado e encerramento pós-merge

## Encerramento

O PR #3 (HEAD `7a4de02`) passou nos seis checks obrigatórios (run 50930217802, tentativa 2), no Codex Review do HEAD exato depois de um achado corrigido e na auditoria separada. Foi mergeado por squash com autorização explícita como `421aa35b3986dfbc97126838c5ff5e3b5a300c0a` (tree `76409d3d6c17c2338b12cd8af204d36b315e79fe`). O CI pós-merge passou (run 50934781616, tentativa 2). Nas duas runs, a primeira tentativa terminou porque o GitHub não tinha runner macOS disponível.
