# Sprint 05 · Dependencies & App Structure

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M03 lessons (21 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m03`: `examples` with the code shown in each lesson, `start` for the learner, `solution` for reference and `requests` with the request bodies. Practice data lives only in memory, and settings use only the installed packages. No dependency changes. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 74 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge. The environment variable of the settings lesson and the startup and shutdown messages were checked by hand on Linux only.

## Acceptance criteria

- [x] AC-05.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-05.02 · Trilingual specification and evidence scope
- [x] AC-05.03 · Exactly seven M03 lessons, 21 localized files
- [x] AC-05.04 · Controlled lesson structure and navigation validated
- [x] AC-05.05 · 106 IDs, paths and dependencies preserved; 74 entries planned
- [x] AC-05.06 · Published commands, code and responses match the fixed cases
- [x] AC-05.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-05.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-05.09 · Negative tests of the smoke, the parser and publication
- [x] AC-05.10 · Six required checks pass with actual logs
- [x] AC-05.11 · Codex Review on exact HEAD and separate audit
- [x] AC-05.12 · Authorized squash and post-merge closure

## Closure

PR #6 (HEAD `7b85e89`) passed the six required checks (run 51053235585, attempt 4), Codex Review on its exact HEAD after two fixed findings, and the separate audit. It was squashed with explicit authorization as `5f7fec373bd141358653943ef1c39db374d62247` (tree `596fc8c664a09c9ed664e416f74b2d3078b1b523`). Post-merge CI passed (run 51121330506, attempt 2).
