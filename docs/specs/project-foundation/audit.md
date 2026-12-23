# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Current state: Sprint 01 closed; AC-01.03 was closed before the release v1.0.0.

Baseline verified 2026-12-21 through the GitHub API: public repository, MIT license, default branch `main`. The root commit `dc78d8d` was created by GitHub with the repository (README only, signature valid) and noreply authorship. At the maintainer's request on 2026-12-21, the creation files that the root commit lacked (MIT `LICENSE` and the GitHub Python `.gitignore` template) were pushed directly to `main` as `c0a1807`, before any ruleset existed, with noreply authorship and no signature. Description, website and six initial topics (fastapi, learning-hub, multilingual, open-source, python, study-guide) were set by the maintainer and read back. Settings: squash merge only, automatic deletion of head branches on, auto-merge off. The maintainer created the active ruleset `main protection` (30138579) before the bootstrap: default branch target, empty bypass list, deletion and force push blocked, pull request required with zero approvals and resolved review threads, squash as the only merge method, linear history, and a required status checks rule with an empty check list and non-strict policy until the real names exist; 01C adds the checks and turns the strict policy on. Zero pull requests, workflow runs, tags or releases before the bootstrap. No release, tag, consumer activation or cross-repository change is authorized.

- Base: `c0a1807a6308f08501585dbeb9e5c83eee13e778`
- Tree: `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`
- Repository: `RamonRDR/fastapi-study-guide`
- Profile: Standard

Validators and their tests use only the Python standard library. The FastAPI smoke installs the hashed lock (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4; 14 packages) in an isolated virtual environment and runs fixed loopback cases; Python versions, packages and platforms beyond the CI runners are not certified. CI results, Codex Review, the pre-merge audit and post-merge evidence remain pending.

## Sprint 01B and 01C closure

PR #1 (HEAD `b8bcc1b`) passed CI on the three runners with both jobs (run 50862567279), Codex Review on its exact HEAD without findings and the separate pre-merge audit. Earlier attempts on `54aa4d4` left the macOS jobs cancelled in the queue before any step ran; `FastAPI Smoke` now waits for `Repository Quality` (`needs`), and no check was disabled. After explicit authorization it was squashed as `5d2149c`; post-merge CI on `main` passed (run 50865313264) and the head branch was deleted. The maintainer then added the six check names (`Repository Quality` and `FastAPI Smoke` on ubuntu-latest, windows-latest and macos-latest) as required checks with the strict policy; readback on 2026-12-21 confirmed them, with an empty bypass list and the other rules unchanged.

## History rewrite by the maintainer

On 2026-12-21 the maintainer rewrote the three commits of `main` with a force push to replace co-author trailers with `Generated-by: Automation tool`. The trees did not change: the creation files are now `13ca23d506b60abf7ba70934bf13e50a8ed733f2` (tree `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`) and the bootstrap is `f721db4e21d2141292a4ae1c28e2e48e70bd6b5e` (tree `72b2570e76baa11273964ffa3418f480ffef6e8c`). The rewritten commits are no longer signed. The ruleset was read back afterwards with all five rules, the strict policy and no bypass.

## Sprint 01D candidate

Adds the planned manifest (13 modules, 106 entries, zero published), the schema and the stdlib validator with 27 negative fixtures, the trilingual preliminary contracts, and the Inventory Service 0.1.0 skeleton: read-only routes over a fictional dataset, served by uvicorn on `127.0.0.1` and checked by eight fixed contract cases with `urllib`. The new steps run inside the existing jobs, so the required check names do not change, and no dependency was added. CI, Codex Review, the pre-merge audit and post-merge evidence remain pending.

## Sprint 01D closure

PR #2 (HEAD `fe35d71`) passed the six required checks (run 50881440258), Codex Review on its exact HEAD without findings and the separate pre-merge audit. After explicit authorization it was squashed as `5f7b0094a6e830ee2f81f2d3b05fadbe34535a64` (tree `ae549519fc1a7ff4f1dca3c9d7f0bb01322f2d2c`, identical to the HEAD tree, single parent, verified signature). Post-merge CI on `main` passed (run 50886654595), the head branch was deleted and the ruleset was read back unchanged.
