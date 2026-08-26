---
id: PRES-M00-README
title: M00 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, presentation, revealjs]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and keyed to stable slide identifiers. Original diagrams under `assets/diagrams/` are course-owned and contain no cohort-specific values.

## Validate

```bash
cd ../../../09-tools/presentations
python validate_presentations.py
```

## Preview Cadre Deck

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M00 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open the generated M00 deck from `http://localhost:8000/`.

## Student Deck

```bash
python build_presentations.py --module M00 --profile standalone-student
```

## Web-App Import

```bash
python build_presentations.py --module M00 --profile app-import
```

The app-import ZIP contains the student-safe Markdown, manifest, and referenced assets. It must not contain `speaker-notes.md`.

## Delivery Notes

- The deck supports approximately 32–40 slides and extensive live demonstrations.
- Complete commands and examples remain in student notes and the instructor guide.
- Use the cohort environment brief for actual services, accounts, addresses, and support routes.
- Live demonstrations require prepared-output fallback.
- Consecutive interpretation requires short speaking units and deliberate pauses.
