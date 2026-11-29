---
id: PRES-M10-README
title: M10 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [presentation, revealjs, active-directory, ad-cs, esc1]
module: M10
---

# M10 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only.

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M10
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M10 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.

## Boundary

The presentation intentionally uses concept language and workflow. Do not add resolved ESC1 commands, public exploit syntax, raw certificate material, or Part 2 PoC content to slides.
