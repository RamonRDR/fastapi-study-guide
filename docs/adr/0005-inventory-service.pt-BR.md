# Inventory Service e catálogo de referência

[English](0005-inventory-service.md) · [Português](0005-inventory-service.pt-BR.md) · [Español](0005-inventory-service.es.md)

Status: proposto no PR de bootstrap; aceito só depois do squash autorizado. Afirmações de implementação continuam limitadas a evidências verificadas.

Quem estuda constrói o Inventory Service, uma API de estoque fictícia, módulo a módulo, com a stack FastAPI fixada. Ele continua a Inventory Practice API do HTTP & API Study Guide, mas aqui quem estuda escreve o servidor. Cada módulo tem um ponto de partida e uma solução de referência em pastas separadas; a persistência usa SQLite com SQLAlchemy 2.x, e migrations do Alembic a partir do módulo de persistência. O PostgreSQL aparece só como nota opcional, apontando para o SQL Study Guide. O esqueleto e os casos fixos de contrato chegam na Sprint 01D. O catálogo canônico de referência (cerca de 100 entradas lógicas em 12 categorias, como parâmetros de path operations, opções de campos do Pydantic, padrões de dependências, classes de resposta, helpers de status, utilitários de segurança e opções do uvicorn) chega na Sprint 13.

Revisar por meio de ADR revisado; preservar revisões anteriores.
