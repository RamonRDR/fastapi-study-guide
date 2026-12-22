# Política de dependências e fixação de versões

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

Este é o primeiro guia do Learning Hub cujo conteúdo precisa de pacotes de terceiros. Validadores, ferramentas de QA e seus testes unitários usam só a biblioteca padrão do Python. A stack do FastAPI (hoje FastAPI, uvicorn, SQLAlchemy, Alembic, PyJWT, pwdlib com argon2-cffi e python-multipart, com suas dependências; httpx entra na sprint que precisar dele primeiro) é declarada com versões exatas em `requirements/runtime.in` e instalada apenas a partir de `requirements/runtime.txt`, um lock com hashes SHA-256 para cada pacote, usando `--require-hashes` e só wheels. Um job dedicado do CI instala o lock num ambiente virtual isolado e roda o smoke fixo em loopback; as sprints seguintes acrescentam exemplos, soluções e desafios a esse job. As atualizações acontecem em PRs focados, com o motivo, a data da verificação e as versões alteradas; o validador rejeita pins frouxos, entradas sem hash e divergência entre a entrada e o lock. As lições citam as versões verificadas; qualquer outra versão é não verificada.

Revisar por meio de ADR revisado; preservar revisões anteriores.
