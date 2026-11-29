---
id: PRES-M06-README
title: M06 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [presentation, revealjs, active-directory, initial-access]
module: M06
---

# M06 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and is merged only into the cadre standalone profile.

The deck is intentionally small. M06 is delivered through short theory segments, instructor demonstrations, individual practical execution, result interpretation, and evidence review rather than a slide-heavy lecture. Exact operational commands and expected lab outputs remain represented by the approved placeholders in the module notes and controlled instructor pack.

## Package Contents

- `presentation.yaml` — manifest and Reveal.js configuration.
- `slides.md` — student-safe slide source.
- `speaker-notes.md` — cadre-only notes keyed to slide identifiers.
- `assets/` — presentation-specific assets when later required.

## Delivery Guidance

Use one or two slides to establish each technique family, then move to the instructor demonstration and student practical. Return to the mitigation and strategy slides after the practical outputs are visible.

Do not add working commands, credentials, populated outputs, or instructor-only validation values to `slides.md`.

## Validate

```bash
.venv/bin/python 09-tools/presentations/validate_presentations.py
```

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M06
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Build Student-Safe Standalone Deck

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M06 --profile standalone-student
```

## Build Application-Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M06 --profile app-import
```

Inspect generated packages before delivery. The student and app-import profiles must not contain `speaker-notes.md`, populated command packs, credentials, or cadre-only fallback outputs.
