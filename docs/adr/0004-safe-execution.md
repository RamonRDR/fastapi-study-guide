# Safe execution & least privilege

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Practice servers bind only to `127.0.0.1` on ephemeral or documented ports, without administrator rights. SQLite databases live in temporary or clearly disposable directories. Data is fictional; secret keys and tokens are clearly marked examples, and configuration comes from environment variables, never from committed values. No real credentials, accounts or third-party APIs are used in lessons, exercises or CI, and proxies are bypassed for loopback. Smoke tests run fixed cases only; learner code is never executed in CI or on a server. Destructive operations (deleting records, dropping tables, downgrading migrations) are explained with their effect and a reset path.

Revisit through a reviewed ADR; preserve prior revisions.
