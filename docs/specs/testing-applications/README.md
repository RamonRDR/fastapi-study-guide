# Sprint 09 · Testing FastAPI Apps

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M07 lessons (21 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m07`: `examples` with the code shown in each lesson, `start` for the learner and `solution` for reference. httpx2, which the installed `TestClient` requires, and pytest are the only new direct dependencies. The validators and the unit tests of this repository still use only the standard library. `start/main.py` has one planted error on purpose, corrected in `solution`. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 42 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` runs each published test command and compares its output and exit code. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge. This module has test commands instead of server commands and requests. The time and the alignment that pytest prints are not compared.

## Acceptance criteria

- [x] AC-09.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-09.02 · Trilingual specification and evidence scope
- [x] AC-09.03 · Exactly seven M07 lessons, 21 localized files
- [x] AC-09.04 · Controlled lesson structure and navigation validated
- [x] AC-09.05 · 106 IDs, paths and dependencies preserved; 42 entries planned
- [x] AC-09.06 · Published commands, code and responses match the fixed cases
- [x] AC-09.07 · Examples, start and solution folders separate and consistent with the lessons
- [x] AC-09.08 · Loopback-only practice with fictional data and no real credentials
- [x] AC-09.09 · Negative tests of the smoke, the parser and publication
- [x] AC-09.10 · The required checks pass with actual logs
- [x] AC-09.11 · Codex Review on exact HEAD and separate audit
- [x] AC-09.12 · Authorized squash and post-merge closure

## Closure

PR #11 (HEAD `ce83d27`) passed the required checks (run 51164057779, attempt 1), Codex Review on its exact HEAD after two fixed findings, and the separate audit. It was squashed with explicit authorization as `0dc1dd4fc39e3e484e0b750ef236f2b84f2c4f7a` (tree `34dde8f75ec15870e96fb2c99d04155e3626c97a`). Post-merge CI passed (run 51167052594, attempt 1).
