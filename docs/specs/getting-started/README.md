# Sprint 02 · Getting Started & Environment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M00 lessons (24 Markdown documents), published under curriculum contract 0.1.0, and the M00 practice in `inventory-service/steps/m00`, with a `start` folder for the learner and a `solution` folder for reference. The Inventory Service 0.1.0, its dataset, the dependency lock, entry IDs, prerequisites and the 98 remaining planned entries do not change. English is canonical; PT-BR and ES share objectives, sequence, code and expected results. The guide status is in-progress while only some entries are published.

## Evidence scope

The M00 smoke starts each published server command on `127.0.0.1` with an ephemeral port and sends the published requests with `urllib` and curl. It compares status, media type and exact bodies, except for the documentation pages and the OpenAPI document, where it compares only status and media type. It also runs the published Python client and checks the log line and the error of the debugging example. Tests require the commands, code and results shown in the three languages to match those cases and files. Lesson Markdown is never executed.

Not verified in CI: the installers, the activation scripts, the browser pages that depend on external files, and automatic reload, which was checked by hand on Linux only. The structure checks do not judge the quality of the text.

## Acceptance criteria

- [x] AC-02.01 · Sprint 01 closure recorded and governance unchanged
- [x] AC-02.02 · Trilingual specification and evidence scope
- [x] AC-02.03 · Exactly eight M00 lessons, 24 localized files
- [x] AC-02.04 · Controlled lesson structure and navigation validated
- [x] AC-02.05 · 106 IDs, paths and dependencies preserved; 98 entries planned
- [x] AC-02.06 · Published commands, code and results match the fixed checks
- [x] AC-02.07 · Start and solution folders separate and consistent with the lessons
- [x] AC-02.08 · Loopback-only practice with fictional data and no credentials
- [x] AC-02.09 · Publication and lesson-structure negative tests
- [x] AC-02.10 · Six required checks pass with actual logs
- [x] AC-02.11 · Codex Review on exact HEAD and separate audit
- [x] AC-02.12 · Authorized squash and post-merge closure

## Closure

PR #3 (HEAD `7a4de02`) passed the six required checks (run 50930217802, attempt 2), Codex Review on its exact HEAD after one fixed finding, and the separate audit. It was squashed with explicit authorization as `421aa35b3986dfbc97126838c5ff5e3b5a300c0a` (tree `76409d3d6c17c2338b12cd8af204d36b315e79fe`). Post-merge CI passed (run 50934781616, attempt 2). In both runs the first attempt ended because GitHub had no macOS runner available.
