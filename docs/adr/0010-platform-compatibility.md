# Platform & Python compatibility

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Python 3.12 is the version verified in CI on Ubuntu, Windows and macOS. Python 3.11 is the declared floor, because the pinned FastAPI requires it, and stays unverified until CI covers it. Commands are shown for Bash/Zsh and PowerShell where they differ (virtual environment activation, environment variables and paths). A platform, Python version or package version is supported only with CI evidence; anything else is marked unverified.

Revision of 2026-12-22, accepted only after its authorized squash: Ubuntu and Windows are verified and required on every pull request and on `main`. macOS is verified by a weekly run on `main` and by a manual run before each release, and is not a required check. Reason: GitHub often had no macOS runner available, and the jobs waited much longer than they ran. Consequence: an error that happens only on macOS may be found after a merge. A release needs a manual run of its exact commit that passed on the three systems.

Exception of 2026-12-23, accepted by the maintainer for v1.0.0: in the manual run of the release commit (run 51210635523), Ubuntu and Windows passed in full, and on macOS Repository Quality passed, but FastAPI Smoke did not start in three attempts, because GitHub had no macOS runner available. The same job had passed on macOS in Sprint 18 (run 51198523237), and nothing that it runs changed after that. The rule stays the same for the next releases.

Revisit through a reviewed ADR; preserve prior revisions.
