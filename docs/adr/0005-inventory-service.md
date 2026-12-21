# Inventory Service & reference catalog

[English](0005-inventory-service.md) · [Português](0005-inventory-service.pt-BR.md) · [Español](0005-inventory-service.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Learners build the Inventory Service, a fictional inventory API, module by module with the pinned FastAPI stack. It continues the Inventory Practice API of the HTTP & API Study Guide, but here learners write the server. Each module has a starting point and a reference solution in separate folders; persistence uses SQLite through SQLAlchemy 2.x, with Alembic migrations from the persistence module on. PostgreSQL appears only as an optional note pointing to the SQL Study Guide. The skeleton and fixed contract cases arrive in Sprint 01D. The canonical reference catalog (about 100 logical entries in 12 categories, such as path operation parameters, Pydantic field options, dependency patterns, response classes, status helpers, security utilities and uvicorn options) arrives in Sprint 13.

Revisit through a reviewed ADR; preserve prior revisions.
