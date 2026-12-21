# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Current state: Sprint 01B candidate; nothing below is a final acceptance.

Baseline verified 2026-12-21 through the GitHub API: public repository, MIT license, default branch `main`. The root commit `dc78d8d` was created by GitHub with the repository (README only, signature valid) and noreply authorship. At the maintainer's request on 2026-12-21, the creation files that the root commit lacked (MIT `LICENSE` and the GitHub Python `.gitignore` template) were pushed directly to `main` as `c0a1807`, before any ruleset existed, with noreply authorship and no signature. Description, website and six initial topics (fastapi, learning-hub, multilingual, open-source, python, study-guide) were set by the maintainer and read back. Settings: squash merge only, automatic deletion of head branches on, auto-merge off. The maintainer created the active ruleset `main protection` (30138579) before the bootstrap: default branch target, empty bypass list, deletion and force push blocked, pull request required with zero approvals and resolved review threads, squash as the only merge method, linear history, and a required status checks rule with an empty check list and non-strict policy until the real names exist; 01C adds the checks and turns the strict policy on. Zero pull requests, workflow runs, tags or releases before the bootstrap. No release, tag, consumer activation or cross-repository change is authorized.

- Base: `c0a1807a6308f08501585dbeb9e5c83eee13e778`
- Tree: `8df5e97b93c2687758ccc3c9cc39e3c1289ed90a`
- Repository: `RamonRDR/fastapi-study-guide`
- Profile: Standard

Validators and their tests use only the Python standard library. The FastAPI smoke installs the hashed lock (FastAPI 0.168.4, uvicorn 0.58.0, Pydantic 2.14.4; 14 packages) in an isolated virtual environment and runs fixed loopback cases; Python versions, packages and platforms beyond the CI runners are not certified. CI results, Codex Review, the pre-merge audit and post-merge evidence remain pending.
