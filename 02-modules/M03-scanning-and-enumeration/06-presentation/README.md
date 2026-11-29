---
id: PRES-M03-README
title: M03 Presentation
type: presentation-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [presentation, revealjs, scanning, enumeration]
module: M03
---

# M03 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and maps to every slide identifier.

The core deck supports the 75-minute concept block. Appendix slides support selected demonstrations and optional expansion. Complete command workflows remain in the student notes and LAB-02 quick reference so the deck can focus on decisions and interpretation.

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M03
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Student-Safe Standalone Build

```bash
cd 09-tools/presentations
.venv/bin/python 09-tools/presentations/build_presentations.py --module M03 --profile standalone-student
```

## Application Import Package

```bash
cd 09-tools/presentations
.venv/bin/python 09-tools/presentations/build_presentations.py --module M03 --profile app-import
```

The generated ZIP is written under `dist/presentations/app-import`. Generated `dist/` files are non-authoritative and must not be edited manually.

## Delivery Controls

- Confirm slide IDs and speaker-note headings remain aligned.
- Use the prepared output assets when live scanning is unavailable.
- Do not add exploit commands or credentials to student slides.
- Keep the TCP/8080 custom-flag command in speaker-led context and restate its narrow authorization.
- Use appendix slides only after the required concept chain is complete or where the practical requires the demonstration.
