---
id: PRES-M00-README
title: M00 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, presentation, revealjs]
module: M00
---

# M00 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and keyed to stable slide identifiers. Original diagrams under `assets/diagrams/` are course-owned and contain no cohort-specific values.

## Validate

```bash
.venv/bin/python 09-tools/presentations/validate_presentations.py
```

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M00
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Student Deck

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M00 --profile standalone-student
```

## Web-App Import

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M00 --profile app-import
```

The app-import ZIP contains the student-safe Markdown, manifest, and referenced assets. It must not contain `speaker-notes.md`.

## Delivery Notes

- The deck supports approximately 32–40 slides and extensive live demonstrations.
- Complete commands and examples remain in student notes and the instructor guide.
- Use the cohort environment brief for actual services, accounts, addresses, and support routes.
- Live demonstrations require prepared-output fallback.
- Consecutive interpretation requires short speaking units and deliberate pauses.
