# Inventory Service y catálogo de referencia

[English](0005-inventory-service.md) · [Português](0005-inventory-service.pt-BR.md) · [Español](0005-inventory-service.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Quien estudia construye el Inventory Service, una API de inventario ficticia, módulo a módulo, con el stack de FastAPI fijado. Continúa la Inventory Practice API del HTTP & API Study Guide, pero aquí quien estudia escribe el servidor. Cada módulo tiene un punto de partida y una solución de referencia en carpetas separadas; la persistencia usa SQLite con SQLAlchemy 2.x, y migraciones de Alembic a partir del módulo de persistencia. PostgreSQL aparece solo como nota opcional, que apunta al SQL Study Guide. El esqueleto y los casos fijos de contrato llegan en el Sprint 01D. El catálogo canónico de referencia (unas 100 entradas lógicas en 12 categorías, como parámetros de path operations, opciones de campos de Pydantic, patrones de dependencias, clases de respuesta, helpers de status, utilidades de seguridad y opciones de uvicorn) llega en el Sprint 13.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
