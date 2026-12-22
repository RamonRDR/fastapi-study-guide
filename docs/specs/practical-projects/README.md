# Sprint 12 · Practical Projects

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M10 practical projects (24 Markdown documents), published under curriculum contract 0.1.0: three Junior, three Mid-level and two Senior. Each folder in `projects/` has `start` for the learner, `solution` as one possible answer, and the same fixed tests in both. Each project gives a scenario, instructions, expected results, validation and a rubric of 100 points for self-assessment. There is no new dependency. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 20 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, commands and expected results.

## Evidence scope

`python -m scripts.project_smoke` runs the published test commands and compares the summary of pytest with `projects/cases.json`: in `start` the fixed tests must fail, and in `solution` all must pass. Tests require the same commands and results in the three languages, the same fixed files in both folders and rubrics that add up to 100. In the project about tests, the fixed tests put nine errors in a temporary copy of the application, one at a time, and require the learner's tests to notice each one. Project Markdown is never executed.

Not verified: the learner's own projects; the written plan of the versioned contract and the written review of the last project, which are evaluated with the rubric; any real deployment; and the quality of the text, which the structure checks do not judge.

## Acceptance criteria

- [x] AC-12.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-12.02 · Trilingual specification and evidence scope
- [x] AC-12.03 · Exactly eight M10 projects, 24 localized files, in the approved levels
- [x] AC-12.04 · Controlled project structure and navigation validated
- [x] AC-12.05 · 106 IDs, paths and dependencies preserved; 20 entries planned
- [x] AC-12.06 · Published commands and results match the fixed cases
- [x] AC-12.07 · Fixed tests fail in start and pass in solution, with identical fixed files
- [x] AC-12.08 · Fictional data, no real credentials and no real deployment
- [x] AC-12.09 · Negative tests of the project structure and of the smoke
- [x] AC-12.10 · The required checks pass with actual logs
- [x] AC-12.11 · Codex Review on exact HEAD and separate audit
- [x] AC-12.12 · Authorized squash and post-merge closure

## Closure

PR #14 (HEAD `e219d71`) passed the required checks (run 51173952834, attempt 1), Codex Review on its exact HEAD after four resolved findings, and the separate audit. It was squashed with explicit authorization as `6644b473911f2d9633c80c62d2aca5d8db75f4c0` (tree `b392632c907a476cc774e11eedb3e421a080d33f`). Post-merge CI passed (run 51175644332, attempt 1).
