# Sprint 21 · Final Release v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the [release notes](../../releases/v1.0.0.md) in three languages, the changelog of version 1.0.0, the version in the README and the updated security policy. There is no change in the lessons, projects, reference, assessments, Inventory Service or dependency lock.

## Order of the publication

1. The pull request passes the required checks, Codex Review and a separate audit, and the maintainer authorizes the squash.
2. A manual run of the exact commit of `main` passes on Ubuntu, Windows and macOS ([ADR-0010](../../adr/0010-platform-compatibility.md)).
3. The maintainer saves the topics and the preview image in the settings of GitHub.
4. With another authorization, the annotated tag `v1.0.0` is created on that commit, and then the GitHub Release. The tag does not move afterwards.
5. A last pull request points the reference lock to the release and records the closure.

Until the fourth step, version 1.0.0 is a candidate. The integration with the Learning Hub is not part of this sprint and needs its own authorization.

## Acceptance criteria

- [ ] AC-21.01 · Previous sprint closure recorded and governance unchanged
- [ ] AC-21.02 · Release notes in three languages with the same structure
- [ ] AC-21.03 · Numbers of the notes compared with the manifest and the catalogs by a test
- [ ] AC-21.04 · Known limitations stated in the notes
- [ ] AC-21.05 · Changelog with version 1.0.0 and the development history
- [ ] AC-21.06 · No change in the curriculum, the practice or the dependencies
- [ ] AC-21.07 · Required checks with actual logs, Codex Review on exact HEAD and separate audit
- [ ] AC-21.08 · Authorized squash and verified `main`
- [ ] AC-21.09 · Manual run of the exact commit on Ubuntu, Windows and macOS
- [ ] AC-21.10 · Topics and preview image saved by the maintainer
- [ ] AC-21.11 · Authorized annotated tag and GitHub Release on the verified commit
- [ ] AC-21.12 · Reference lock on the release and closure recorded
