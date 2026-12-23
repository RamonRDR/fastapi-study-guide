# Sprint 18 · Curriculum Final QA

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: a last quality pass over the published guide, before the visual identity, the presentation and the release. This sprint adds `scripts/curriculum_qa.py`, a read-only check that keeps the three languages aligned and the addresses inside a policy, runs it in CI, records the review and corrects what it found. It changes four sentences of the lessons. No entry, ID, path, example, fixed case, dependency or lock changes.

## Method

The mechanical check reads every tracked Markdown file: 454 documents in 151 groups of three languages, with the 106 curriculum entries, and the English template of pull requests. In each group, the number of lines, the levels of the headings and the code blocks must be the same. A block marked `text` may be translated; any other block must be identical, byte by byte. In the curriculum pages, the inline code must also be the same. The files must stay in a subset of Markdown that the check can compare, without raw HTML. The 990 addresses must be local, a reserved example name, a practice SQLite file, the documentation of JSON Schema or the address to clone this repository. Unfinished text markers are refused. The other checks of CI continue without change: they run the lessons, projects, reference entries, answers and reviewed codes.

The human review started with the parts that make technical claims. The concepts, the common errors and the safety notes of the 78 lessons were read in the three languages. The scenarios, instructions and rubrics of the 8 projects, the 100 reference entries, the 36 quiz questions, the 12 challenges, the 24 interview answers and the 3 mock interviews were read in English. Doubtful claims were tested with the versions of the lock.

## Findings

| ID | Severity | Where | Observed | Correction |
| --- | --- | --- | --- | --- |
| QA18-001 | Major | M06, CORS, common errors | The text said that `*` does not work together with credentials. In the installed version, the middleware then accepts the origin of whoever asks, so any page could read private answers | The danger is explained, with the name of the option |
| QA18-002 | Minor | M02, Pydantic basics, common errors | The text said that an attribute without a type hint does not become a field. Pydantic refuses to create the class | Rewritten with an example |
| QA18-003 | Minor | M00, Python environment, concepts | The text named only FastAPI and Uvicorn as the direct packages, but the file has ten since later sprints | The other libraries are mentioned |
| QA18-004 | Minor | M02, field types, Spanish | One lesson used another word for cents than the rest of the guide | The same word everywhere |

The first run of the check gave 63 warnings, and none was an error of the guide: they came from rules copied from another guide, such as a refusal of SQLite addresses and of the fictional SKU XXX-999. The rules were adapted, with tests for what must still be refused. The comparison of the languages found no difference.

## Evidence and limitations

Twenty-three mutations, each one disabling a rule, were tried, and a test notices all of them. The workflow also runs by hand on Ubuntu, Windows and macOS for this sprint, because the lessons from Sprint 07 on had no result on macOS yet; the result is recorded in the pull request. The exact commit of the release needs its own run on the three systems.

Not verified: every sentence outside the sections above, whether external documentation is online, and the quality of the translation by a native reviewer of Spanish.

## Acceptance criteria

- [x] AC-18.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-18.02 · Trilingual specification with method, findings and limitations
- [x] AC-18.03 · Read-only check of every tracked Markdown file, in CI
- [x] AC-18.04 · The three languages have the same lines, headings, code blocks and inline code of the curriculum
- [x] AC-18.05 · Addresses inside the policy and no unfinished text
- [x] AC-18.06 · Human review recorded with its coverage
- [x] AC-18.07 · Each finding corrected in the languages that it affects
- [x] AC-18.08 · IDs, paths, examples, fixed cases, dependencies and reference lock unchanged
- [x] AC-18.09 · Tests of the check, with mutations
- [x] AC-18.10 · Manual run on Ubuntu, Windows and macOS, with the result in the pull request
- [x] AC-18.11 · Required checks with actual logs, Codex Review on exact HEAD and separate audit
- [x] AC-18.12 · Authorized squash and post-merge closure

## Closure

PR #20 (HEAD `6cd13ef`) passed the required checks (run 51198208980, attempt 1), Codex Review on its exact HEAD with no findings, and the separate audit. It was squashed with explicit authorization as `022fcc185a918085db25e60609cf142e2479f980` (tree `8caa1d6f304ba3fa5241c3a910efc24ecf690e0f`). Post-merge CI passed (run 51201905181, attempt 1).
