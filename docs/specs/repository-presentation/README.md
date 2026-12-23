# Sprint 20 · README & Repository Presentation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the README in three languages in the standard of the other guides, a page with the [full curriculum](../../curriculum.md), and the check `scripts/presentation.py` in CI. There is no change in the lessons, projects, reference or assessments, and no new dependency.

## Decision

The first part of each README is generated: the slogan, the banner, the language buttons, the links to the Learning Hub and to the other guides, the links of the author, the technical badges and the table of the modules. The titles, links, counts and versions come from the manifest, the catalogs and the hashed lock, so they cannot become old without an error. The text between these parts is written by hand.

The old README listed the 106 entries. The list moved to its own page, also generated, and the README shows one line for each module.

Raw HTML stays forbidden in the guide. The only exception is the exact generated part of the three READMEs, and the same is true for the external addresses of the badges.

## Evidence scope

The numbers of tests in the badges are a snapshot of one run on `main`, with its link and date; they do not change by themselves. The badge of macOS has no number: this system runs once a week and before each release ([ADR-0010](../../adr/0010-platform-compatibility.md)).

Not verified: the images of shields.io and GitHub, which come from outside the repository, and how the README looks in every application. The topics and the preview image are settings of GitHub that only the maintainer can save.

## Acceptance criteria

- [x] AC-20.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-20.02 · README in three languages with the same structure
- [x] AC-20.03 · Slogan, banner, language buttons and links to the Learning Hub and the guides
- [x] AC-20.04 · Technical badges with verifiable evidence and no false claim
- [x] AC-20.05 · Table with the 13 modules, first entries and counts from the manifest
- [x] AC-20.06 · Page with the 106 entries in three languages
- [x] AC-20.07 · How to study, prerequisites and safe use explained
- [x] AC-20.08 · No affiliation claim, and authorship and license visible
- [x] AC-20.09 · HTML and external addresses limited to the exact generated parts
- [x] AC-20.10 · Tests of the check for changed, missing and duplicated parts
- [x] AC-20.11 · Required checks with actual logs, Codex Review on exact HEAD and separate audit
- [x] AC-20.12 · Authorized squash and post-merge closure

## Closure

PR #22 (HEAD `24abc0e`) passed the required checks (run 51205374804, attempt 1), Codex Review on its exact HEAD after one fixed finding, and the separate audit. It was squashed with explicit authorization as `126aba1372d3c5904c00fcbb4de8add9a044858b` (tree `ae97e236e7ce845574576f71a4615c3f8789d04c`). Post-merge CI passed (run 51206407283, attempt 1).
