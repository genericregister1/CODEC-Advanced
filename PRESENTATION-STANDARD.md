---
id: DOC-004
title: Presentation Standard
type: presentation-standard
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Presentation Standard

Every module contains a reveal.js-compatible Markdown presentation package under `06-presentation`.

## Authoritative Files

- `slides.md`: student-safe authoritative slide source.
- `presentation.yaml`: sidecar metadata and reveal.js configuration.
- `speaker-notes.md`: cadre-only notes keyed to stable slide identifiers.
- `assets/`: presentation-specific files.

Do not add YAML frontmatter to `slides.md`; reveal.js uses `---` as a horizontal slide separator.

## Separators

- Horizontal slide: a line containing `---`.
- Vertical slide: a line containing `--`.
- Each slide begins with `<!-- slide-id: stable-id -->`.

## Local Delivery

```bash
cd 09-tools/presentations
npm install
python build_presentations.py --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open `http://localhost:8000/` and select the generated module deck.

## Generated Profiles

- `app-import`: ZIP containing manifest, student-safe Markdown, and assets.
- `standalone-student`: portable reveal.js deck without cadre notes.
- `standalone-cadre`: portable reveal.js deck with merged speaker notes.

Generated files are written to `dist/presentations` and are not authoritative.
