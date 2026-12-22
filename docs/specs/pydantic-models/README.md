# Sprint 04 · Pydantic Models & Validation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the nine M02 lessons (27 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m02`: `examples` with the code shown in each lesson, `start` for the learner, `solution` for reference and `requests` with the request bodies. Practice data lives only in memory. No dependency changes. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 81 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge.

## Acceptance criteria

- [x] AC-04.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-04.02 · Trilingual specification and evidence scope
- [x] AC-04.03 · Exactly nine M02 lessons, 27 localized files
- [x] AC-04.04 · Controlled lesson structure and navigation validated
- [x] AC-04.05 · 106 IDs, paths and dependencies preserved; 81 entries planned
- [x] AC-04.06 · Published commands, code and responses match the fixed cases
- [x] AC-04.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-04.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-04.09 · Negative tests of the smoke, the parser and publication
- [x] AC-04.10 · Six required checks pass with actual logs
- [x] AC-04.11 · Codex Review on exact HEAD and separate audit
- [x] AC-04.12 · Authorized squash and post-merge closure

## Closure

PR #5 (HEAD `1cdeda3`) passed the six required checks (run 51033852982, attempt 2), Codex Review on its exact HEAD after two fixed findings, and the separate audit. It was squashed with explicit authorization as `18a43f3326133ef1ed57f60e984bb4df665f8b11` (tree `c40456bdcf24a9160f25dff038c396fc6c040270`). Post-merge CI passed (run 51037981781, attempt 4).
