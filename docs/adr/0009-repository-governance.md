# Repository governance & CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Each PR: scope approval, verify baseline, authorized branch, implementation/tests, PR, Actions logs, Codex Review on exact HEAD, fix and revalidate findings, separate Final Pre-Merge Audit, explicit squash authorization, squash, post-merge main CI/commit/tree/parent/branch/protection verification, closure. No direct push to main, auto-merge, bypass, force push, or unresolved review threads. Conventional Commits in English; maintainer noreply authorship; verify actual metadata. Signal green is not permission. The maintainer created the active ruleset `main protection` before the bootstrap PR (PR required, squash only, linear history, resolved conversations, no bypass, no force push or deletion of main, auto-delete head branches); strict required checks are added by the administrator only after their real names appear in CI, and are read back before further work. Never disable checks to merge. CI runs two jobs on Ubuntu and Windows, and also on macOS in the weekly and manual runs (ADR-0010): Repository Quality (standard library only) and FastAPI Smoke (hashed lock in an isolated virtual environment), which runs after Repository Quality so the macOS jobs do not compete for a runner; actions are pinned by SHA with read-only permissions and timeouts.

Revisit through a reviewed ADR; preserve prior revisions.
