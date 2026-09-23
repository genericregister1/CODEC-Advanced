---
id: DOC-086
title: Reveal.js Course Theme
type: presentation-theme
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: []
---
# Reveal.js Course Theme

The reveal.js course theme provides shared styling for generated course presentations.

## Purpose

`course-theme.css` is copied into generated decks by the presentation build tooling. The theme should keep slide styling consistent across modules without requiring module authors to add custom CSS.

## Authoring Guidance

- Keep module-specific styling minimal.
- Prefer semantic slide structure in `slides.md` over per-slide custom formatting.
- Do not introduce external network dependencies for normal deck rendering.
- Validate presentation builds after changing shared theme assets.
- Confirm that both app-import and standalone presentation profiles still render acceptably.

## Validation

Run the presentation validation tooling after theme changes:

```bash
python 09-tools/presentations/validate_presentations.py
python 09-tools/presentations/build_presentations.py --profile app-import
```

Standalone reveal.js builds additionally require the npm dependencies documented in `09-tools/presentations/README.md`.
