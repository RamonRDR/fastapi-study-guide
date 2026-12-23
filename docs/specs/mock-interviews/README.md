# Sprint 16 · Mock Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the three mock interviews of M12 (nine Markdown documents), published under curriculum contract 0.1.0: Junior, 30 minutes; Mid-level, 45; and Senior, 60. Each one has an introduction, technical questions of the bank, a code review, a design task and the candidate's questions, with a schedule and criteria. `interviews/mocks/catalog.json` is the only source. There is no new dependency. The Inventory Service 0.1.0, its dataset, entry IDs and prerequisites do not change. No planned entry remains, so the status of the guide in the manifest is now `published`; this is about the content and is not a release. English is canonical; PT-BR and ES share parts, times, criteria and code.

## Evidence scope

`python -m scripts.interview_pages` requires the pages to be equal to the output of the catalogs, the time of the parts to be the time of the mock, and the questions to belong to its level. `python -m scripts.assessment_smoke` also executes the code of the three reviews, with fictional data, and proves the wrong results that the criteria name. No program evaluates the candidates. After 1.0.0, each part except the technical questions, which the bank already answers, also has a sample answer in the section for the interviewer. A test requires these answers in three languages and out of the tasks shared with the candidate; the checker accepts a catalog without them, because release 1.0.0 does not have them.

Not verified: the text of the sample answers, which people review and no program executes; the defects that the criteria explain but the code does not execute, which are the shared session, the blocking query, the missing limit and the loss of an invoice; whether the times are comfortable with real candidates; and the relation between the points and a real interview.

## Acceptance criteria

- [x] AC-16.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-16.02 · Trilingual specification and evidence scope
- [x] AC-16.03 · Exactly three mocks, 9 localized files
- [x] AC-16.04 · 30, 45 and 60 minutes, equal to the sum of the parts
- [x] AC-16.05 · Questions of the bank with the level of each mock
- [x] AC-16.06 · 106 IDs, paths and dependencies preserved; no entry planned
- [x] AC-16.07 · Criteria separate from the tasks shared with the candidate
- [x] AC-16.08 · Human evaluation, without a program or AI that grades
- [x] AC-16.09 · Defects of the reviewed code executed and negative tests
- [x] AC-16.10 · The required checks pass with actual logs
- [x] AC-16.11 · Codex Review on exact HEAD and separate audit
- [x] AC-16.12 · Authorized squash and post-merge closure

## Closure

PR #18 (HEAD `000430e`) passed the required checks (run 51185829544, attempt 1), Codex Review on its exact HEAD after one fixed finding, and the separate audit. It was squashed with explicit authorization as `211588b9790a5e4eee51541c0ffa5005cad4b45a` (tree `cc479aaf7fbdf770ef6c75afc83da0d9bb1f7c26`). Post-merge CI passed (run 51188356204, attempt 1).
