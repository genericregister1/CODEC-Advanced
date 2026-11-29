---
id: PRES-M02-README
title: M02 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [presentation, revealjs, file-transfer]
module: M02
---

# M02 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only. Original presentation assets are stored in `assets/`.

The primary deck supports the 45-minute `P1-M02-01` concept and demonstration block. Optional-method slides are placed after the core summary and may be skipped without breaking the narrative.

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M02
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Student and App Packages

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M02 --profile standalone-student
.venv/bin/python 09-tools/presentations/build_presentations.py --module M02 --profile app-import
```

Generated files are written under `dist/presentations` and are not authoritative source files.

## Delivery Controls

- Use short speaking units to support consecutive interpretation.
- Keep exact practical commands in student notes and LAB-01 quick reference.
- Do not add public payloads, download-and-execute examples, credentials, or instructor-only service details to slides.
- Skip appendix slides unless core readiness and available time permit optional expansion.
