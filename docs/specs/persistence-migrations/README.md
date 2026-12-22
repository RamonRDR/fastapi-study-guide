# Sprint 07 · Persistence, ORM & Migrations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the nine M05 lessons (27 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m05`: `examples` with the code shown in each lesson, `start` for the learner, `solution` for reference and `requests` with the request bodies. Practice data lives in local SQLite files that Git ignores; the smoke uses temporary files. SQLAlchemy and Alembic are the only new direct dependencies. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 58 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge. The migration commands that write files in the start folder were checked by hand on Linux only.

## Acceptance criteria

- [ ] AC-07.01 · Previous sprint closure recorded and governance unchanged
- [ ] AC-07.02 · Trilingual specification and evidence scope
- [ ] AC-07.03 · Exactly nine M05 lessons, 27 localized files
- [ ] AC-07.04 · Controlled lesson structure and navigation validated
- [ ] AC-07.05 · 106 IDs, paths and dependencies preserved; 58 entries planned
- [ ] AC-07.06 · Published commands, code and responses match the fixed cases
- [ ] AC-07.07 · Examples, start and solution folders separate and consistent with the lessons
- [ ] AC-07.08 · Loopback-only practice with fictional data and no real credentials
- [ ] AC-07.09 · Negative tests of the smoke, the parser and publication
- [ ] AC-07.10 · The required checks pass with actual logs
- [ ] AC-07.11 · Codex Review on exact HEAD and separate audit
- [ ] AC-07.12 · Authorized squash and post-merge closure
