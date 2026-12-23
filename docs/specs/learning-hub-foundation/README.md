# Sprint 17 · Learning Hub Foundation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the guide side of the integration with the Learning Hub, and nothing else. This sprint adds `schemas/revision-lock.schema.json` (lock 1.0.0), a reference lock in `tests/fixtures/learning-hub/reference-lock.json`, the read-only consumer `scripts/learning_hub_consumer.py` with its tests, one CI step and the [integration contract](integration-contract.md). The design is the one of the HTTP & API Study Guide, which the Learning Hub already uses. There is no new dependency and no change in the curriculum. The registry of the Learning Hub, the other guides and the website do not change, and nothing is released: the integration after the release needs separate approval.

## Pinned content

The reference lock names the release v1.0.0: commit `d1bb4a77bfd2480849cd7ad2f5ff95f77429238a`, tree `1a26171c122a07c8f183e271a92fae760ebb08aa`, 830 regular files and 3,919,653 bytes, with 13 modules and 106 published entries. It named `main` after Sprint 16 (`211588b`) until the release; the eight blob IDs are the same in the two commits. It locks the Git blob IDs of eight data files, the manifest 0.1.0 and the Inventory Service contract 0.1.0. It is data for tests and CI, not an active lock of a site, and it does not name the commit that adds it.

## Evidence scope

The tests build disposable repositories with Git commands and prove each rejection: shape and versions of the lock, missing and mixed revisions, symlinks, submodules and executable files, unsafe names and collisions, changed and missing locked files, corrupted bytes, and limits of files, bytes, size, path length and time, a lock with too much nesting and a failure of the temporary folder. With the real pinned guide, they change one file at a time (a lesson, a reference page, a quiz page, a mock page, a question bank, the status of the guide and an entry that is still planned) and require a rejection. They also check that the repository does not change, that no staging folder is left, and a local rollback: a broken candidate keeps the current lock, a valid candidate is chosen only after it passes, and going back gives the same inventory. CI checks out the full history and fails if the pinned commit is missing.

Twenty-two mutations, each one disabling a check, were tried: a test notices 20 of them. The other two are second barriers: another check stops the same case first or right after. Not verified: the signature of the commits, because a Git ID is not a signature; hostile programs that change the staging folder at the same time; the quality of the texts, which people review; and the real integration in the Learning Hub.

## Acceptance criteria

- [x] AC-17.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-17.02 · Trilingual specification and integration contract 1.0.0
- [x] AC-17.03 · Lock schema 1.0.0 with a strict shape, exact versions and eight locked files
- [x] AC-17.04 · Reference lock with the approved commit after Sprint 16, not active and not self-referential
- [x] AC-17.05 · Trusted tooling only; the content of the snapshot is never checked out, imported or executed
- [x] AC-17.06 · Git objects by full ID, without replacement objects, lazy fetch or network
- [x] AC-17.07 · Only regular files in safe paths, with limits of files, bytes, size and time
- [x] AC-17.08 · Private and disposable staging, exact inventory and unchanged repository
- [x] AC-17.09 · Curriculum, reference, assessment and interview checks on the staged bytes
- [x] AC-17.10 · Real positive case, negative cases and local rollback
- [x] AC-17.11 · Required checks with actual logs, Codex Review on exact HEAD and separate audit
- [x] AC-17.12 · Authorized squash and post-merge closure, without a change in the registry, another guide, the website or a release

## Closure

PR #19 (HEAD `4ca4ff8`) passed the required checks (run 51195323514, attempt 1), Codex Review on its exact HEAD after three resolved findings, and the separate audit. It was squashed with explicit authorization as `7799a14ce2938ba2375b1a54e23d80ab825072f5` (tree `10b036190dae7a4f810b1aa0652808c5114972df`). Post-merge CI passed (run 51197246081, attempt 1).
