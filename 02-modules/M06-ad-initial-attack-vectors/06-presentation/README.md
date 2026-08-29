---
id: PRES-M06-README
title: M06 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [presentation, revealjs, active-directory, initial-access]
module: M06
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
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
python 09-tools/presentations/validate_presentations.py
```

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M06 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open `http://localhost:8000/` and select M06.

## Build Student-Safe Standalone Deck

```bash
python build_presentations.py --module M06 --profile standalone-student
```

## Build Application-Import Package

```bash
python build_presentations.py --module M06 --profile app-import
```

Inspect generated packages before delivery. The student and app-import profiles must not contain `speaker-notes.md`, populated command packs, credentials, or cadre-only fallback outputs.
