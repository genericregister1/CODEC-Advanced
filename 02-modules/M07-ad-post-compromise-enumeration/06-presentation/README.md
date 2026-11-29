---
id: PRES-M07-README
title: M07 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [presentation, revealjs, active-directory, post-compromise, enumeration]
module: M07
---

# M07 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only and is merged only into the cadre standalone profile.

The deck is intentionally compact. M07 is delivered through short framing segments, instructor demonstrations, student practical execution, artifact interpretation, evidence review, and handoff preparation rather than a slide-heavy lecture. Exact operational commands, resolved credentials, populated outputs, and instructor-only validation values remain outside `slides.md`.

## Package Contents

- `presentation.yaml` — manifest and Reveal.js configuration.
- `slides.md` — student-safe slide source.
- `speaker-notes.md` — cadre-only notes keyed to slide identifiers.
- `assets/` — presentation-specific diagrams and media.

## Delivery Guidance

Use the slides to establish the operational boundary and decision models. Move quickly to the practical sections for host enumeration, NXC/LDAP collection, ldapdomaindump, BloodHound CE import, and evidence handoff.

Do not add working private command packs, exact credentials, live domain answers, or populated BloodHound path solutions to `slides.md`.

## Validate

```bash
.venv/bin/python 09-tools/presentations/validate_presentations.py
```

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M07
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Build Student-Safe Standalone Deck

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M07 --profile standalone-student
```

## Build Application-Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M07 --profile app-import
```

Inspect generated packages before delivery. The student and app-import profiles must not contain `speaker-notes.md`, populated command packs, credentials, real BloodHound solution paths, or cadre-only fallback outputs.
