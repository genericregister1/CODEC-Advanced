---
id: PRES-M08-README
title: M08 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-31
tags: [presentation, revealjs, active-directory]
module: M08
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# M08 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and maps to the stable slide identifiers in the slide deck.

The deck is intentionally compact. M08 is delivered through instructor explanation, demonstration, individual student execution, evidence review, and handoff discussion rather than dense slide content.

## Deck Structure

- M08 boundary and handoff.
- Post-compromise decision model.
- Pass-the-password and pass-the-hash.
- SAM, LSA, LSASS.
- Dumping and cracking.
- Kerberoasting.
- Token impersonation.
- LNK file attacks.
- GPP and Mimikatz.
- Strategy and M09 handoff.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M08 --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

## Import Package

```bash
python build_presentations.py --module M08 --profile app-import
```

Generated files are written under `dist/presentations` and are not authoritative source files.
