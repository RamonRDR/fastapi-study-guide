# Governança do repositório e CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

Cada PR: aprovação do escopo, baseline verificada, branch autorizado, implementação/testes, PR, logs do Actions, Codex Review no HEAD exato, correção e revalidação dos achados, Final Pre-Merge Audit separada, autorização explícita de squash, squash, verificação pós-merge (CI da main, commit, tree, parent, branch e proteção) e encerramento. Sem push direto na main, auto-merge, bypass, force push ou threads de revisão sem resolver. Conventional Commits em inglês; autoria noreply do mantenedor; conferir os metadados reais. Sinal verde não é autorização. O mantenedor criou o ruleset ativo `main protection` antes do PR de bootstrap (PR obrigatório, só squash, histórico linear, conversas resolvidas, sem bypass, sem force push ou exclusão da main, branches apagados automaticamente); os checks obrigatórios estritos são adicionados pelo administrador só depois que os nomes reais aparecem no CI, e são lidos de volta antes de seguir. Nunca desativar checks para mergear. O CI roda dois jobs no Ubuntu e no Windows, e também no macOS nas execuções semanais e manuais (ADR-0010): Repository Quality (só biblioteca padrão) e FastAPI Smoke (lock com hashes num ambiente virtual isolado), que roda depois do Repository Quality para os jobs de macOS não disputarem runner; as actions são fixadas por SHA, com permissões só de leitura e timeouts.

Revisar por meio de ADR revisado; preservar revisões anteriores.
