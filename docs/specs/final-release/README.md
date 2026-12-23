# Sprint 21 · Final Release v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the [release notes](../../releases/v1.0.0.md) in three languages, the changelog of version 1.0.0, the version in the README and the updated security policy. There is no change in the lessons, projects, reference, assessments, Inventory Service or dependency lock.

## Order of the publication

1. The pull request passes the required checks, Codex Review and a separate audit, and the maintainer authorizes the squash.
2. A manual run of the exact commit of `main` passes on Ubuntu, Windows and macOS ([ADR-0010](../../adr/0010-platform-compatibility.md)).
3. The maintainer saves the topics and the preview image in the settings of GitHub.
4. With another authorization, the tag `v1.0.0` is created on that commit, and then the GitHub Release. The tag does not move afterwards.
5. A last pull request points the reference lock to the release and records the closure.

Until the fourth step, version 1.0.0 is a candidate. The integration with the Learning Hub is not part of this sprint and needs its own authorization.

## Acceptance criteria

- [x] AC-21.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-21.02 · Release notes in three languages with the same structure
- [x] AC-21.03 · Numbers of the notes compared with the manifest and the catalogs by a test
- [x] AC-21.04 · Known limitations stated in the notes
- [x] AC-21.05 · Changelog with version 1.0.0 and the development history
- [x] AC-21.06 · No change in the curriculum, the practice or the dependencies
- [x] AC-21.07 · Required checks with actual logs, Codex Review on exact HEAD and separate audit
- [x] AC-21.08 · Authorized squash and verified `main`
- [ ] AC-21.09 · Manual run of the exact commit on Ubuntu, Windows and macOS
- [x] AC-21.10 · Topics and preview image saved by the maintainer
- [x] AC-21.11 · Authorized tag and GitHub Release on the verified commit
- [x] AC-21.12 · Reference lock on the release and closure recorded

## Closure

PR #23 (HEAD `71a92bb`) passed the required checks (run 51209670661, attempt 1), Codex Review on its exact HEAD with no findings, and the separate audit. It was squashed with explicit authorization as `d1bb4a77bfd2480849cd7ad2f5ff95f77429238a` (tree `1a26171c122a07c8f183e271a92fae760ebb08aa`). Post-merge CI passed (run 51210614950, attempt 1). The maintainer published the [release v1.0.0](../../releases/v1.0.0.md) on 2026-12-23, on that commit.

There were two differences from the plan. AC-21.09 stays open: FastAPI Smoke did not start on macOS, and the maintainer accepted the exception recorded in [ADR-0010](../../adr/0010-platform-compatibility.md). The plan asked for an annotated tag, but the tag was created by the release page of GitHub, so it is a simple tag, like the ones of the SQL and HTTP guides.
