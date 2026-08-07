---
id: PRES-M10-README
title: M10 Presentation
type: presentation-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [presentation, revealjs, active-directory, ad-cs, esc1]
module: M10
---

# M10 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only.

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

## Boundary

The presentation intentionally uses concept language and preserved placeholders. Do not add resolved ESC1 commands, public exploit syntax, raw certificate material, or Part 2 PoC content to slides.
