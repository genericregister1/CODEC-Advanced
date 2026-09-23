---
id: PRES-M11-README
title: M11 Presentation
type: presentation-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [presentation, revealjs, pivoting, persistence-awareness]
module: M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

The presentation supports a two-hour module. Ligolo-ng is the required student-follow practical. Proxychains, portproxy, and persistence-awareness are instructor quick demonstrations or compressed discussion items as timing requires.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M11 --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

## Import Package

```bash
python build_presentations.py --module M11 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.

## Delivery Notes

- Keep student-facing slides conceptual and boundary-focused.
- Keep exact live commands in the instructor guide and lab quick reference.
- Do not add persistence script content to slides.
- Use speaker notes for instructor-only timing and demo-control reminders.
