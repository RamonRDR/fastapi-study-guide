# Dependency policy & version pinning

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

This is the first guide of the Learning Hub whose content needs third-party packages. Validators, QA tooling and their unit tests use only the Python standard library. The FastAPI stack (today FastAPI, uvicorn, SQLAlchemy, Alembic, PyJWT, pwdlib with argon2-cffi and python-multipart, with their dependencies; httpx is added by the sprint that first needs it) is declared with exact versions in `requirements/runtime.in` and installed only from `requirements/runtime.txt`, a lock with SHA-256 hashes for every package, using `--require-hashes` and wheels only. A dedicated CI job installs the lock in an isolated virtual environment and runs the fixed loopback smoke; later sprints add examples, solutions and challenges to that job. Updates happen in focused PRs that state the reason, the verification date and the changed versions; the validator rejects loose pins, unhashed entries and drift between the input and the lock. Lessons name the verified versions; any other version is unverified.

Revisit through a reviewed ADR; preserve prior revisions.
