---
id: PRES-M07-README
title: M07 Presentation
type: presentation-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [presentation, revealjs, active-directory, post-compromise, enumeration]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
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
python 09-tools/presentations/validate_presentations.py
```

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M07 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open `http://localhost:8000/` and select M07.

## Build Student-Safe Standalone Deck

```bash
python build_presentations.py --module M07 --profile standalone-student
```

## Build Application-Import Package

```bash
python build_presentations.py --module M07 --profile app-import
```

Inspect generated packages before delivery. The student and app-import profiles must not contain `speaker-notes.md`, populated command packs, credentials, real BloodHound solution paths, or cadre-only fallback outputs.
