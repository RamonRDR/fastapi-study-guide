# Sprint 06 · Errors & Responses

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M04 lessons (21 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m04`: `examples` with the code shown in each lesson, `start` for the learner, `solution` for reference and `requests` with the request bodies. Practice data lives only in memory. No dependency changes. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 67 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge.

## Acceptance criteria

- [x] AC-06.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-06.02 · Trilingual specification and evidence scope
- [x] AC-06.03 · Exactly seven M04 lessons, 21 localized files
- [x] AC-06.04 · Controlled lesson structure and navigation validated
- [x] AC-06.05 · 106 IDs, paths and dependencies preserved; 67 entries planned
- [x] AC-06.06 · Published commands, code and responses match the fixed cases
- [x] AC-06.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-06.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-06.09 · Negative tests of the smoke, the parser and publication
- [x] AC-06.10 · Six required checks pass with actual logs
- [x] AC-06.11 · Codex Review on exact HEAD and separate audit
- [x] AC-06.12 · Authorized squash and post-merge closure

## Closure

PR #7 (HEAD `3bf4391`) passed the required checks (run 51126346596, attempt 3), Codex Review on its exact HEAD after one fixed finding, and the separate audit. It was squashed with explicit authorization as `c6a541d91ab4999412d45a6385cc341361860063` (tree `351af15cf5b6cfd2ccb63597495b89115124ae88`). Post-merge CI on that commit passed on Ubuntu and Windows (run 51139900512); its last macOS job was still waiting for a GitHub runner when this was recorded. The next commit on `main`, `f687ede`, passed the four required checks (run 51152745350, attempt 1).
