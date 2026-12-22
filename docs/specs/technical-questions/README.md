# Sprint 15 · Technical Interview Questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the page of technical interview questions of M12 (three Markdown documents), published under curriculum contract 0.1.0: 24 questions, eight for each level, each one with a sample answer, three criteria, a follow-up question and a lesson. `interviews/questions/bank.json` is the only source. There is no new dependency. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the three remaining planned entries do not change. English is canonical; PT-BR and ES share questions, criteria and order.

## Evidence scope

`python -m scripts.interview_pages` generates the pages again in memory and requires the published files to be equal. The bank must have the approved number of questions, all the languages, three criteria for each question and published lessons. No program evaluates the answers of the learners.

Not verified: the technical content of the sample answers, which was reviewed by reading and by the lessons, but is not executed; whether two people would give the same points; and the relation between the points and the result of a real interview.

## Acceptance criteria

- [ ] AC-15.01 · Previous sprint closure recorded and governance unchanged
- [ ] AC-15.02 · Trilingual specification and evidence scope
- [ ] AC-15.03 · Exactly one page of questions, 3 localized files
- [ ] AC-15.04 · 24 questions, 8 for each level
- [ ] AC-15.05 · Sample answer, three criteria and a follow-up in each question
- [ ] AC-15.06 · 106 IDs, paths and dependencies preserved; 3 entries planned
- [ ] AC-15.07 · Questions separate from the answers, for practice
- [ ] AC-15.08 · Human self-assessment, without a program or AI that grades
- [ ] AC-15.09 · Negative tests of the bank
- [ ] AC-15.10 · The required checks pass with actual logs
- [ ] AC-15.11 · Codex Review on exact HEAD and separate audit
- [ ] AC-15.12 · Authorized squash and post-merge closure
