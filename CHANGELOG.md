# Changelog

[English](CHANGELOG.md) · [Português](docs/localized/CHANGELOG.pt-BR.md) · [Español](docs/localized/CHANGELOG.es.md)

## Unreleased

- Learning Hub update: the README hub block now also links Software Testing, and the [related guides register](docs/specs/learning-hub-foundation/related-guides.md) covers it. Lessons, catalogs, tags and releases are unchanged.

## 1.1.0

[Release notes](docs/releases/v1.1.0.md)

- Mock interviews: each part of the three mocks that the question bank does not answer now has a sample answer, in three languages, in the section for the interviewer. Tasks, code, criteria and times are unchanged.
- CI: runs only on Ubuntu and Windows. The macOS job and the weekly run were removed, because GitHub often had no macOS runner available ([ADR-0010](docs/adr/0010-platform-compatibility.md)). macOS is no longer verified. Lessons are unchanged.
- Learning Hub integration: the guide is registered in the Learning Hub, and the other guides and the maintainer's profile link to it. The README has a link to a new [related guides register](docs/specs/learning-hub-foundation/related-guides.md), which maps its topics to the other five guides. Lessons and catalogs are unchanged.

## 1.0.0

[Release notes](docs/releases/v1.0.0.md)

The first version has the complete curriculum in three languages, the Inventory Service and its practice folders, the projects, the reference, the assessments, the integration contract and the V1 visual identity.

### Development history

- Version 1.0.0 published on 2026-12-23 (`d1bb4a7`). The reference lock now names the release.
- Sprint 21 candidate: release notes in three languages, with their numbers compared with the curriculum, and the version in the README; no change in the curriculum.
- Sprint 20 merged (`126aba1`).
- Sprint 20 candidate: README in the standard of the Learning Hub in three languages, a generated page with the 106 entries and an offline check of titles, links, counts and versions; no new dependency.
- Sprint 19 merged (`38cf858`).
- Sprint 19 candidate: visual identity V1, with a pink lightning bolt chosen by the maintainer, 22 original files, 21 shared badges and an offline check of files, origin and card numbers; no new dependency.
- Sprint 18 merged (`022fcc1`).
- Sprint 18 candidate: final review of the curriculum in three languages, with four corrections in the lessons (one of them about CORS with credentials), and a read-only check of languages, addresses and unfinished text in CI; no new dependency.
- Sprint 17 merged (`7799a14`).
- Sprint 17 candidate: Learning Hub integration contract 1.0.0, revision lock schema, a read-only consumer that checks a pinned commit without running it, and local rollback tests; no change in the curriculum and no new dependency.
- Sprint 16 merged (`211588b`).
- Sprint 16 candidate: three mock interviews of 30, 45 and 60 minutes with schedules, code reviews and rubrics, in three languages; the 106 planned entries are published; no new dependency.
- Sprint 15 merged (`d2702b1`).
- Sprint 15 candidate: 24 technical interview questions with sample answers, rubrics for self-assessment and follow-up questions, in three languages; no new dependency.
- Sprint 14 merged (`6d7386b`).
- Sprint 14 candidate: 36 quiz questions with deterministic grading and 12 challenges checked by fixed cases, in three languages; no new dependency.
- Sprint 13 merged (`9b31daf`).
- Sprint 13 candidate: the M11 FastAPI reference, 100 entries in 12 categories and three languages (36 files), generated from one catalog, with executed examples; no new dependency.
- Sprint 12 merged (`6644b47`).
- Sprint 12 candidate: eight M10 practical projects in three languages (24 files), with start and solution folders, fixed tests, rubrics and a project smoke; no new dependency.
- Sprint 11 merged (`4622ec2`).
- Sprint 11 candidate: seven M09 lessons in three languages (21 files), with examples, start and solution folders and fixed cases; no new dependency.
- Sprint 10 merged (`8755314`).
- Sprint 10 candidate: seven M08 lessons in three languages (21 files), with examples, start and solution folders and fixed cases; no new dependency.
- Sprint 09 merged (`0dc1dd4`).
- Sprint 09 candidate: seven M07 lessons in three languages (21 files), with examples, start and solution folders and fixed cases; httpx2 2.18.1 and pytest 9.2.0 enter the hashed lock, and the lesson smoke runs the fixed test commands.
- Sprint 08 merged (`f7797d0`).
- Sprint 08 candidate: nine M06 lessons in three languages (27 files), with examples, start and solution folders and fixed cases; PyJWT 2.15.1, pwdlib 0.4.2 with argon2-cffi 25.1.0 and python-multipart 0.0.37 enter the hashed lock, and the lesson smoke follows the token of each login.
- Sprint 07 merged (`97a3e76`).
- Sprint 07 candidate: nine M05 lessons in three languages (27 files), with examples, start and solution folders and fixed cases; SQLAlchemy 2.1.10 and Alembic 1.20.1 enter the hashed lock, and the lesson smoke runs fixed migration commands on disposable SQLite files.
- macOS leaves the required checks: it runs weekly on `main` and manually before each release; pull requests and `main` run on Ubuntu and Windows (ADR-0010).
- Sprint 06 merged (`c6a541d`).
- Sprint 06 candidate: seven M04 lessons in three languages (21 files), with examples, start and solution folders and fixed cases; the lesson smoke also reads header values from request files. No dependency changes.
- Sprint 05 merged (`5f7fec3`).
- Sprint 05 candidate: seven M03 lessons in three languages (21 files), with examples, start and solution folders and fixed cases; no dependency changes.
- Sprint 04 merged (`18a43f3`).
- Sprint 04 candidate: nine M02 lessons in three languages (27 files), with examples, start and solution folders and fixed cases; no dependency changes.
- Sprint 03 merged (`b95bb35`).
- Sprint 03 candidate: eight M01 lessons in three languages (24 files), with examples, start and solution folders and fixed cases; one shared lesson smoke for every module from M01 on.
- Sprint 02 merged (`421aa35`).
- Sprint 02 candidate: eight M00 lessons in three languages (24 files), M00 start and solution folders, fixed M00 smoke with urllib and curl, publication and lesson tests; guide status in-progress.
- Sprint 01D merged (`5f7b009`); Sprint 01 completed.
- Sprint 01D candidate: planned curriculum manifest (13 modules, 106 entries), schema, curriculum validator and negative fixtures, preliminary contracts, Inventory Service 0.1.0 read-only skeleton with fixed contract cases.
- Sprint 01B merged (`5d2149c`, rewritten as `f721db4`); Sprint 01C strict required checks configured.
- Sprint 01B candidate: foundation documents, ten ADRs, repository configuration, bootstrap validator and tests, hashed dependency lock, fixed loopback FastAPI smoke and CI on Ubuntu, Windows and macOS. No release or tag created.
