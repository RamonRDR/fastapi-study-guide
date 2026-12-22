# Sprint 03 · Path Operations & Routing

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M01 lessons (24 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m01`: `examples` with the code shown in each lesson, `start` for the learner, `solution` for reference and `requests` with the request bodies. Practice data lives only in memory. No dependency changes. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 90 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge.

## Acceptance criteria

- [x] AC-03.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-03.02 · Trilingual specification and evidence scope
- [x] AC-03.03 · Exactly eight M01 lessons, 24 localized files
- [x] AC-03.04 · Controlled lesson structure and navigation validated
- [x] AC-03.05 · 106 IDs, paths and dependencies preserved; 90 entries planned
- [x] AC-03.06 · Published commands, code and responses match the fixed cases
- [x] AC-03.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-03.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-03.09 · Negative tests of the smoke, the parser and publication
- [x] AC-03.10 · Six required checks pass with actual logs
- [x] AC-03.11 · Codex Review on exact HEAD and separate audit
- [x] AC-03.12 · Authorized squash and post-merge closure

## Closure

PR #4 (HEAD `83be6ad`) passed the six required checks (run 50951944661, attempt 1), Codex Review on its exact HEAD after one fixed finding, and the separate audit. It was squashed with explicit authorization as `b95bb35208c47dacf42fef5b180b7b67c253259b` (tree `1da4ebca39da2b8b6ef4aa7d22314be3804f0d20`). Post-merge CI passed (run 51031775166, attempt 1).
