# Modelo de avaliação e senioridade

[English](0006-assessment-model.md) · [Português](0006-assessment-model.pt-BR.md) · [Español](0006-assessment-model.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

Perfil Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2) e 3 mocks (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior; a dificuldade é registrada à parte. Os quizzes são corrigidos de forma determinística; os desafios são conferidos por testes fixos com o `TestClient` do FastAPI, que comparam status, cabeçalhos escolhidos e corpos JSON; entrevistas e mocks usam rubricas e autoavaliação humana, nunca correção por IA.

Revisar por meio de ADR revisado; preservar revisões anteriores.
