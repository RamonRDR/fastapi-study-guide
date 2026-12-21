# Platform & Python compatibility

[English](0010-platform-compatibility.md) · [Português](0010-platform-compatibility.pt-BR.md) · [Español](0010-platform-compatibility.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Python 3.12 is the version verified in CI on Ubuntu, Windows and macOS. Python 3.11 is the declared floor, because the pinned FastAPI requires it, and stays unverified until CI covers it. Commands are shown for Bash/Zsh and PowerShell where they differ (virtual environment activation, environment variables and paths). A platform, Python version or package version is supported only with CI evidence; anything else is marked unverified.

Revisit through a reviewed ADR; preserve prior revisions.
