---
id: PRES-M09-README
title: M09 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [presentation, revealjs, active-directory, domain-compromise]
module: M09
---

# M09 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and is merged only into the cadre standalone profile.

The deck is compact and supports the 60-minute strategy block plus transitions into the 120-minute practical. It intentionally uses high-level diagrams and placeholder-governed concepts rather than operational command syntax.

## Validate

From the repository root:

```bash
.venv/bin/python 09-tools/presentations/validate_presentations.py
```

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M09
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Build Student-Safe Standalone Deck

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M09 --profile standalone-student
```

## Build Application-Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M09 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`. Inspect it before delivery; it must contain the manifest, `slides.md`, and approved assets only. It must not contain `speaker-notes.md` or module cadre files.
