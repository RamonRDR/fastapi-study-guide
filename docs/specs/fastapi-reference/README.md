# Sprint 13 · FastAPI Reference

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the 12 categories of the M11 FastAPI reference (36 Markdown documents), published under curriculum contract 0.1.0, with the 100 planned entries. `reference/catalog.json` is the only source: each entry has a purpose, a signature with the most useful options, an example and a lesson. When no lesson teaches the item, the page says that it appears only in the reference and links the closest lesson. There is no new dependency. The Inventory Service 0.1.0, its dataset, entry IDs, prerequisites and the 8 remaining planned entries do not change. English is canonical; PT-BR and ES share entries, sequence, signatures and code.

## Evidence scope

`python -m scripts.reference_pages` generates the pages again in memory and requires the published files to be equal. `python -m scripts.reference_smoke` executes every Python example against the locked versions, checks that the documented object and options exist, and reads each uvicorn command with the parser of uvicorn, without starting a server.

Not verified: the options of `pytest.raises` and `create_engine`, which accept any name and are confirmed only by the examples; the effect of the uvicorn options on a running server; options that the signatures leave out; and the quality of the text, which the structure checks do not judge.

## Acceptance criteria

- [ ] AC-13.01 · Previous sprint closure recorded and governance unchanged
- [ ] AC-13.02 · Trilingual specification and evidence scope
- [ ] AC-13.03 · Exactly 12 M11 categories, 36 localized files
- [ ] AC-13.04 · 100 entries, with the approved number in each category
- [ ] AC-13.05 · Pages identical to the output of the catalog
- [ ] AC-13.06 · 106 IDs, paths and dependencies preserved; 8 entries planned
- [ ] AC-13.07 · Every Python example executed and every uvicorn command read
- [ ] AC-13.08 · Documented objects and options exist in the locked versions
- [ ] AC-13.09 · Negative tests of the catalog and of the smoke
- [ ] AC-13.10 · The required checks pass with actual logs
- [ ] AC-13.11 · Codex Review on exact HEAD and separate audit
- [ ] AC-13.12 · Authorized squash and post-merge closure
