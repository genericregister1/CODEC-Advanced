---
id: PRES-M10-README
title: M10 Presentation
type: presentation-readme
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
module: M10
---
# Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M10 --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

## Import Package

```bash
python build_presentations.py --module M10 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.
