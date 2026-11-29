---
id: PRES-M08-README
title: M08 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-31
tags: [presentation, revealjs, active-directory]
module: M08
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

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M08
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M08 --profile app-import
```

Generated files are written under `dist/presentations` and are not authoritative source files.
