# Sprint 10 · Async, Background Tasks & Performance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the seven M08 lessons (21 Markdown documents), published under curriculum contract 0.1.0, and the practice in `inventory-service/steps/m08`: `examples` with the code shown in each lesson, `start` for the learner and `solution` for reference. There is no new dependency. `start/main.py` gives correct answers but waits in the wrong places on purpose; `solution` corrects it. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 35 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results.

## Evidence scope

The fixed cases are in `cases.json`. `python -m scripts.lesson_smoke` starts each published server command on `127.0.0.1` with an ephemeral port, once for `urllib` and once for curl, sends the published requests in order and compares status, media type, selected headers and exact bodies. Tests require the commands, files and responses shown in the three languages to be those cases and files. Lesson Markdown is never executed.

Not verified: the learner's own answers to the guided activities, except through the reference solution; Windows PowerShell beyond the documented `curl.exe` rule; and the quality of the text, which the structure checks do not judge. The fixed cases compare facts that do not depend on the speed of the machine, such as the number of queries; the latency numbers of `measure.py` and the behavior with several workers are not compared.

## Acceptance criteria

- [ ] AC-10.01 · Previous sprint closure recorded and governance unchanged
- [ ] AC-10.02 · Trilingual specification and evidence scope
- [ ] AC-10.03 · Exactly seven M08 lessons, 21 localized files
- [ ] AC-10.04 · Controlled lesson structure and navigation validated
- [ ] AC-10.05 · 106 IDs, paths and dependencies preserved; 35 entries planned
- [ ] AC-10.06 · Published commands, code and responses match the fixed cases
- [ ] AC-10.07 · Examples, start and solution folders separate and consistent with the lessons
- [ ] AC-10.08 · Loopback-only practice with fictional data and no real credentials
- [ ] AC-10.09 · Negative tests of the smoke, the parser and publication
- [ ] AC-10.10 · The required checks pass with actual logs
- [ ] AC-10.11 · Codex Review on exact HEAD and separate audit
- [ ] AC-10.12 · Authorized squash and post-merge closure
