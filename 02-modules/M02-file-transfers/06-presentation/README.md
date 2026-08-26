---
id: PRES-M02-README
title: M02 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [presentation, revealjs, file-transfer]
module: M02
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only. Original presentation assets are stored in `assets/`.

The primary deck supports the 45-minute `P1-M02-01` concept and demonstration block. Optional-method slides are placed after the core summary and may be skipped without breaking the narrative.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M02 --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

Open the generated M02 deck from the local index.

## Student and App Packages

```bash
python build_presentations.py --module M02 --profile standalone-student
python build_presentations.py --module M02 --profile app-import
```

Generated files are written under `dist/presentations` and are not authoritative source files.

## Delivery Controls

- Use short speaking units to support consecutive interpretation.
- Keep exact practical commands in student notes and LAB-01 quick reference.
- Do not add public payloads, download-and-execute examples, credentials, or instructor-only service details to slides.
- Skip appendix slides unless core readiness and available time permit optional expansion.
