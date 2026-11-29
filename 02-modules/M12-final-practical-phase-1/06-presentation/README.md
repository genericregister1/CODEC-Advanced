---
id: PRES-M12-README
title: M12 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [presentation, revealjs, final-practical]
module: M12
---

# M12 Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

The M12 deck is a compact briefing and debrief framework for the Phase 1 final practical. It is not a theory deck and must not disclose target IP addresses, credentials, or the productive attack chain.

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M12
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Build Student-Safe Standalone Deck

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M12 --profile standalone-student
```

## Build Application-Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M12 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`. Inspect it before delivery; it must not contain `speaker-notes.md`, target addresses, credentials, hint ladder, milestone matrix, or solution-path material.

## Delivery Notes

- Keep the opening brief under 30 minutes.
- Use the deck to enforce scope, evidence, stop conditions, and report expectations.
- Use the debrief slides only after technical work stops.
- Do not turn the briefing into a walkthrough.
