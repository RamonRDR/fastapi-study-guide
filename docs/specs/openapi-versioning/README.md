# Sprint 11 · OpenAPI, Contracts & Versioning

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M09 lessons (21 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m09`: `examples` with the code shown in each lesson, `start` for the learner and `solution` for reference. There is no new dependency. The deprecation and sunset dates are fictional. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 28 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge. WebSockets are checked with `TestClient`, not through uvicorn, and GraphQL is explained without an executable example.

## Acceptance criteria

- [x] AC-11.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-11.02 · Trilingual specification and evidence scope
- [x] AC-11.03 · Exactly seven M09 lessons, 21 localized files
- [x] AC-11.04 · Controlled lesson structure and navigation validated
- [x] AC-11.05 · 106 IDs, paths and dependencies preserved; 28 entries planned
- [x] AC-11.06 · Published commands, code and responses match the fixed cases
- [x] AC-11.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-11.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-11.09 · Negative tests of the smoke, the parser and publication
- [x] AC-11.10 · The required checks pass with actual logs
- [x] AC-11.11 · Codex Review on exact HEAD and separate audit
- [x] AC-11.12 · Authorized squash and post-merge closure

## Closure

PR #13 (HEAD `b090876`) passed the required checks (run 51171650231, attempt 1), Codex Review on its exact HEAD after two fixed findings, and the separate audit. It was squashed with explicit authorization as `4622ec27d7a3b7c6e57fb91a7c0191c7e676cd86` (tree `9f5bb629ac4a56989851df11a01be3359a48976c`). Post-merge CI passed (run 51172709693, attempt 1).
