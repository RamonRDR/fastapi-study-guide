# Sprint 08 · Authentication, Authorization & Security

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the nine M06 lessons (27 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m06`: `examples` with the code shown in each lesson, `start` for the learner, `solution` for reference and `requests` with the request bodies. PyJWT, pwdlib, argon2-cffi and python-multipart are the only new direct dependencies. Users, passwords and API keys are fictional; signing keys are random and exist only while a server runs. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 49 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge. Access tokens change on every login, so the cases show the word TOKEN in their place. CORS is checked through headers, not in a real browser.

## Acceptance criteria

- [x] AC-08.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-08.02 · Trilingual specification and evidence scope
- [x] AC-08.03 · Exactly nine M06 lessons, 27 localized files
- [x] AC-08.04 · Controlled lesson structure and navigation validated
- [x] AC-08.05 · 106 IDs, paths and dependencies preserved; 49 entries planned
- [x] AC-08.06 · Published commands, code and responses match the fixed cases
- [x] AC-08.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-08.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-08.09 · Negative tests of the smoke, the parser and publication
- [x] AC-08.10 · The required checks pass with actual logs
- [x] AC-08.11 · Codex Review on exact HEAD and separate audit
- [x] AC-08.12 · Authorized squash and post-merge closure

## Closure

PR #10 (HEAD `e086ad6`) passed the required checks (run 51159336541, attempt 1), Codex Review on its exact HEAD with no findings, and the separate audit. It was squashed with explicit authorization as `f7797d00d8627c6cb81cc5d4e7b01c55f224f83e` (tree `d48df043951b3176d26caceee7c7ff8f151f7adb`). Post-merge CI passed (run 51162244980, attempt 1).
