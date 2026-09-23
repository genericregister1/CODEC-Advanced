---
id: PRES-M09-README
title: M09 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [presentation, revealjs, active-directory, domain-compromise]
module: M09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and is merged only into the cadre standalone profile.

The deck is compact and supports the 60-minute strategy block plus transitions into the 120-minute practical. It intentionally uses high-level diagrams and placeholder-governed concepts rather than operational command syntax.

## Validate

From the repository root:

```bash
python 09-tools/presentations/validate_presentations.py
```

## Preview Locally

```bash
cd 09-tools/presentations
npm install
python build_presentations.py --module M09 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open `http://localhost:8000/` and select M09.

## Build Student-Safe Standalone Deck

```bash
python build_presentations.py --module M09 --profile standalone-student
```

## Build Application-Import Package

```bash
python build_presentations.py --module M09 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`. Inspect it before delivery; it must contain the manifest, `slides.md`, and approved assets only. It must not contain `speaker-notes.md` or module cadre files.
