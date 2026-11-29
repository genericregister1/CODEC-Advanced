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

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M01
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M01 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.

## Asset Notes

The presentation does not require raw source screenshots. Any visual examples selected from `../assets/source-screenshots/` must be manually reviewed and sanitized before being copied into `06-presentation/assets/` or displayed during delivery.
