# Sprint 19 · Visual Identity

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the visual identity V1 of the guide. This sprint adds 22 original files (11 images, each one in SVG and PNG), 21 badges shared with the other guides, the page of the [assets](../../assets/learning-hub/README.md), the [origin and SHA-256](asset-provenance.json) of each file, and the check `scripts/validate_assets.py` in CI. The README does not change yet: that is Sprint 20. There is no change in the curriculum and no new dependency.

## Decision

The maintainer received four options on one sheet, on dark and light backgrounds and in small sizes, and chose the lightning bolt in pink, `#EC4899`. The hexagon, braces, code symbol, book, sizes and layout are the ones of the other guides; only the symbol in the center and the color change. The official logo of FastAPI also has a bolt; this one has another shape and color, and nothing suggests the support of its authors.

The pink has a contrast of 5.37:1 with the navy background and 3.37:1 with the light one, so it is used in shapes, not in small text. At 24 pixels, the book and the code symbol lose detail. The images have the text as shapes, so they do not need a font.

## Evidence scope

The check reads each file with the standard library: exact list of files, SHA-256, size of each image, and a closed list of SVG elements and attributes, without scripts, external addresses or live text (six older shared badges keep their original text). The card shows 13 modules, 106 entries, 8 projects and 36 quizzes, and these numbers are compared with the curriculum. The shared badges are equal, byte by byte, to the ones of the Learning Hub at the commit in the origin file. The PNG files were exported from the SVG files with Chromium.

Not verified: how each site shows the preview image, which the maintainer must upload in the settings of GitHub, and the opinion of readers about the art.

## Acceptance criteria

- [x] AC-19.01 · Previous sprint closure recorded and governance unchanged
- [x] AC-19.02 · Art chosen by the maintainer before the implementation
- [x] AC-19.03 · Same geometry and layout of the other guides
- [x] AC-19.04 · 22 original files, in SVG and PNG, with the approved sizes
- [x] AC-19.05 · 21 shared badges equal to their source
- [x] AC-19.06 · Origin and SHA-256 of each file recorded
- [x] AC-19.07 · SVG files without scripts, external addresses or live text
- [x] AC-19.08 · Numbers of the card compared with the curriculum
- [x] AC-19.09 · Page of the assets in three languages, with authorship and licenses
- [x] AC-19.10 · Tests of the check for changed, missing and extra files
- [x] AC-19.11 · Required checks with actual logs, Codex Review on exact HEAD and separate audit
- [x] AC-19.12 · Authorized squash and post-merge closure

## Closure

PR #21 (HEAD `595a3f8`) passed the required checks (run 51202849098, attempt 1), Codex Review on its exact HEAD with no findings, and the separate audit. It was squashed with explicit authorization as `38cf8587abc72f60ce8a8ea9f659585c80dfc0fd` (tree `88e1dc3240a2ca7f5bccea3cb009c3c5c3ccdb8f`). Post-merge CI passed (run 51204284530, attempt 1).
