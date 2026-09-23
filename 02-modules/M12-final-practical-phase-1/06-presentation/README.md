---
id: PRES-M12-README
title: M12 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [presentation, revealjs, final-practical]
module: M12
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# M12 Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

The M12 deck is a compact briefing and debrief framework for the Phase 1 final practical. It is not a theory deck and must not disclose target IP addresses, credentials, or the productive attack chain.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M12 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open `http://localhost:8000/` and select M12.

## Build Student-Safe Standalone Deck

```bash
python build_presentations.py --module M12 --profile standalone-student
```

## Build Application-Import Package

```bash
python build_presentations.py --module M12 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`. Inspect it before delivery; it must not contain `speaker-notes.md`, target addresses, credentials, hint ladder, milestone matrix, or solution-path material.

## Delivery Notes

- Keep the opening brief under 30 minutes.
- Use the deck to enforce scope, evidence, stop conditions, and report expectations.
- Use the debrief slides only after technical work stops.
- Do not turn the briefing into a walkthrough.
