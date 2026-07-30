---
id: PRES-M08-README
title: M08 Presentation
type: presentation-readme
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
module: M08
---
# Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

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

The ZIP is written under `dist/presentations/app-import`.
