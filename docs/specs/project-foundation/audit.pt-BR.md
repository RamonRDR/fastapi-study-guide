# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Estado atual: candidato da Sprint 01B; nada abaixo é aceite final.

Baseline verificada em 2026-12-21 pela API do GitHub: repositório público, licença MIT, branch padrão `main`. O commit raiz `dc78d8d` foi criado pelo GitHub junto com o repositório (só o README, assinatura válida), com autoria noreply. A pedido do mantenedor, em 2026-12-21, os arquivos de criação que faltavam no commit raiz (o `LICENSE` MIT e o modelo `.gitignore` Python do GitHub) foram enviados direto para a `main` como `c0a1807`, antes de existir qualquer ruleset, com autoria noreply e sem assinatura. A descrição, o site e os seis topics iniciais (fastapi, learning-hub, multilingual, open-source, python, study-guide) foram definidos pelo mantenedor e lidos de volta. Configurações: só squash merge, exclusão automática de branches ligada, auto-merge desligado. O mantenedor criou o ruleset ativo `main protection` (30138579) antes do bootstrap: alvo na branch padrão, lista de bypass vazia, exclusão e force push bloqueados, PR obrigatório com zero aprovações e threads de revisão resolvidas, squash como único método de merge, histórico linear e uma regra de status checks obrigatórios com lista vazia e política não estrita até os nomes reais existirem; a 01C adiciona os checks e liga a política estrita. Zero PRs, execuções de workflow, tags ou releases antes do bootstrap. Nenhuma release, tag, ativação de consumidor ou alteração entre repositórios está autorizada.

- Base: `c0a1807a6308f08501585dbeb9e5c83eee13e778`
- Tree: `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`
- Repositório: `RamonRDR/fastapi-study-guide`
- Perfil: Standard

Os validadores e seus testes usam só a biblioteca padrão do Python. O smoke do FastAPI instala o lock com hashes (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4; 14 pacotes) num ambiente virtual isolado e roda casos fixos em loopback; versões do Python, pacotes e plataformas além dos runners do CI não são certificados. Os resultados do CI, o Codex Review, a auditoria pré-merge e as evidências pós-merge continuam pendentes.
