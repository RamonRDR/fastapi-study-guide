# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado atual: Sprint 01 encerrada; o AC-01.03 foi fechado antes da release v1.0.0.

Baseline verificada em 2026-12-21 pela API do GitHub: repositório público, licença MIT, branch padrão `main`. O commit raiz `dc78d8d` foi criado pelo GitHub junto com o repositório (só o README, assinatura válida), com autoria noreply. A pedido do mantenedor, em 2026-12-21, os arquivos de criação que faltavam no commit raiz (o `LICENSE` MIT e o modelo `.gitignore` Python do GitHub) foram enviados direto para a `main` como `c0a1807`, antes de existir qualquer ruleset, com autoria noreply e sem assinatura. A descrição, o site e os seis topics iniciais (fastapi, learning-hub, multilingual, open-source, python, study-guide) foram definidos pelo mantenedor e lidos de volta. Configurações: só squash merge, exclusão automática de branches ligada, auto-merge desligado. O mantenedor criou o ruleset ativo `main protection` (30138579) antes do bootstrap: alvo na branch padrão, lista de bypass vazia, exclusão e force push bloqueados, PR obrigatório com zero aprovações e threads de revisão resolvidas, squash como único método de merge, histórico linear e uma regra de status checks obrigatórios com lista vazia e política não estrita até os nomes reais existirem; a 01C adiciona os checks e liga a política estrita. Zero PRs, execuções de workflow, tags ou releases antes do bootstrap. Nenhuma release, tag, ativação de consumidor ou alteração entre repositórios está autorizada.

- Base: `c0a1807a6308f08501585dbeb9e5c83eee13e778`
- Tree: `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`
- Repositório: `RamonRDR/fastapi-study-guide`
- Perfil: Standard

Os validadores e seus testes usam só a biblioteca padrão do Python. O smoke do FastAPI instala o lock com hashes (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4; 14 pacotes) num ambiente virtual isolado e roda casos fixos em loopback; versões do Python, pacotes e plataformas além dos runners do CI não são certificados. Os resultados do CI, o Codex Review, a auditoria pré-merge e as evidências pós-merge continuam pendentes.

## Encerramento das Sprints 01B e 01C

O PR #1 (HEAD `b8bcc1b`) passou no CI nos três runners com os dois jobs (run 50862567279), no Codex Review do HEAD exato sem achados e na auditoria pré-merge separada. Tentativas anteriores em `54aa4d4` deixaram os jobs do macOS cancelados na fila antes de qualquer passo; agora o `FastAPI Smoke` espera o `Repository Quality` (`needs`), e nenhum check foi desativado. Depois da autorização explícita, foi mergeado por squash como `5d2149c`; o CI pós-merge na `main` passou (run 50865313264) e a branch foi apagada. Em seguida, o mantenedor adicionou os seis nomes de check (`Repository Quality` e `FastAPI Smoke` em ubuntu-latest, windows-latest e macos-latest) como checks obrigatórios com a política estrita; a leitura de volta em 2026-12-21 confirmou os checks, a lista de bypass vazia e as demais regras sem mudança.

## Reescrita do histórico pelo mantenedor

Em 2026-12-21, o mantenedor reescreveu os três commits da `main` com um force push para trocar os trailers de coautoria por `Generated-by: Automation tool`. As trees não mudaram: os arquivos de criação agora são `13ca23d506b60abf7ba70934bf13e50a8ed733f2` (tree `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`) e o bootstrap é `f721db4e21d2141292a4ae1c28e2e48e70bd6b5e` (tree `72b2570e76baa11273964ffa3418f480ffef6e8c`). Os commits reescritos não estão mais assinados. O ruleset foi lido de volta depois disso com as cinco regras, a política estrita e sem bypass.

## Candidato da Sprint 01D

Adiciona o manifesto planejado (13 módulos, 106 entradas, nenhuma publicada), o schema e o validador só com a biblioteca padrão com 27 fixtures negativas, os contratos preliminares nos três idiomas e o esqueleto do Inventory Service 0.1.0: rotas só de leitura sobre um conjunto de dados fictício, servidas pelo uvicorn em `127.0.0.1` e conferidas por oito casos fixos de contrato com o `urllib`. Os passos novos rodam dentro dos jobs existentes, então os nomes dos checks obrigatórios não mudam, e nenhuma dependência foi adicionada. O CI, o Codex Review, a auditoria pré-merge e as evidências pós-merge continuam pendentes.

## Encerramento da Sprint 01D

O PR #2 (HEAD `fe35d71`) passou nos seis checks obrigatórios (run 50881440258), no Codex Review do HEAD exato sem achados e na auditoria pré-merge separada. Depois da autorização explícita, foi mergeado por squash como `5f7b0094a6e830ee2f81f2d3b05fadbe34535a64` (tree `ae549519fc1a7ff4f1dca3c9d7f0bb01322f2d2c`, idêntica à do HEAD, um único parent, assinatura verificada). O CI pós-merge na `main` passou (run 50886654595), a branch foi apagada e o ruleset foi lido de volta sem mudanças.
