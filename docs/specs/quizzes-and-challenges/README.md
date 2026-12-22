# Sprint 14 · Quizzes & Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the three quizzes and the challenges of M12 (12 Markdown documents), published under curriculum contract 0.1.0: 36 questions, 12 for each level, and 12 challenges, four for each level, with `start.py` and `solution.py`. `quizzes/bank.json` and `challenges/catalog.json` are the only sources. There is no new dependency. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the four remaining planned entries do not change. English is canonical; PT-BR and ES share questions, options, answers, code and cases.

## Evidence scope

`python -m scripts.quiz` compares letters with the answer key; no part of the grading uses AI. `python -m scripts.assessment_smoke` executes the evidence of 31 answers against the locked versions and the 38 scenarios of the challenges: all must fail with `start.py` and pass with `solution.py`. The pages must be equal to the output of the catalogs.

Not verified: the evidence of five answers about the order without ORDER BY, the header `Sunset`, the loss of a background task, the renaming of a column and a leaked secret, which are explained but not executed; the code of the learners, which runs on their computer without isolation; the order of the lists in two challenges, because the dataset is already in that order; and the effect of several workers.

## Acceptance criteria

- [x] AC-14.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-14.02 · Trilingual specification and evidence scope
- [x] AC-14.03 · Exactly three quizzes and one challenge page, 12 localized files
- [x] AC-14.04 · 36 questions, 12 for each level, with one right answer
- [x] AC-14.05 · 12 challenges, four for each level, with start and solution
- [x] AC-14.06 · 106 IDs, paths and dependencies preserved; 4 entries planned
- [x] AC-14.07 · Deterministic grading, without AI
- [x] AC-14.08 · All scenarios fail with start.py and pass with solution.py
- [x] AC-14.09 · Negative tests of the catalogs, the grading and the checker
- [x] AC-14.10 · The required checks pass with actual logs
- [x] AC-14.11 · Codex Review on exact HEAD and separate audit
- [x] AC-14.12 · Authorized squash and post-merge closure

## Closure

PR #16 (HEAD `9119432`) passed the required checks (run 51181931794, attempt 1), Codex Review on its exact HEAD after two resolved findings, and the separate audit. It was squashed with explicit authorization as `6d7386b6abe35d279d03a19cd0eb136d3f710a20` (tree `e7da5a81959c133ca2111467a83f4f5860871c24`). Post-merge CI passed (run 51182862291, attempt 1).
