---
id: PRES-M01-README
title: M01 Presentation
type: presentation-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-11
tags: [m01, presentation]
module: M01
---

# M01 Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only and contains delivery controls, timing, and safety notes.

## Deck Intent

The deck is intentionally minimal. It frames authorization, research hygiene, sensitive OSINT categories, DNS/CT workflow, search operators, and the evidence checkpoint. Detailed browser tables, DNS tables, and Google search-operator references remain in student notes or the course-wide quick reference.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M01 --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

## Import Package

```bash
python build_presentations.py --module M01 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.

## Asset Notes

The presentation does not require raw source screenshots. Any visual examples selected from `../assets/source-screenshots/` must be manually reviewed and sanitized before being copied into `06-presentation/assets/` or displayed during delivery.
