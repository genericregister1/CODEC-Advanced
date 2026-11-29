---
id: PRES-M05-README
title: M05 Presentation
type: presentation-readme
status: in-review
version: "1.0.1"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [presentation, revealjs, active-directory]
module: M05
---

# M05 Presentation

`slides.md` is the authoritative student-safe Reveal.js source. `speaker-notes.md` is cadre-only.

## Delivery Model

- Ten core slides support the required 45-minute lecture.
- Two appendix slides contain optional or reference material.
- No live demonstration, command, lab, evidence, or practical slide is included.
- Five local SVG diagrams are stored under `assets/diagrams`.
- Every slide has a stable identifier and corresponding speaker notes.

## Normal Slide Flow

```text
title
why-ad
ad-environment
identities-objects
authentication-authorization
logical-hierarchy
supporting-services
policy-delegation-trust
end-to-end
readiness
```

Appendix slides:

```text
appendix-physical-reference
appendix-trust-acl-reference
```

Appendix slides are not part of the normal 45-minute delivery. Use them only when the required core is complete and a student question justifies expansion.

## Assets

| Asset | Purpose |
|---|---|
| `assets/diagrams/workgroup-vs-domain.svg` | Centralized identity comparison |
| `assets/diagrams/lospollos-ad-environment.svg` | Simplified domain environment |
| `assets/diagrams/ad-logical-hierarchy.svg` | Forest/domain/OU/object relationship |
| `assets/diagrams/authentication-authorization-acl.svg` | Group-based permission example |
| `assets/diagrams/end-to-end-domain-access.svg` | Integrated access sequence |

All assets are original course diagrams and are safe for student presentation builds.

## Validate

From the repository root:

```bash
.venv/bin/python 09-tools/presentations/validate_presentations.py
```

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M05
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Build Student-Safe Standalone Deck

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M05 --profile standalone-student
```

## Build Application-Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M05 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`. Inspect the package before delivery. It must contain the manifest, student-safe slides, and approved assets only; it must not contain `speaker-notes.md` or other cadre files.

## Standalone Use Without the Custom Platform

The repository build process packages the local Reveal.js runtime and module assets for standalone use. Instructors who use a separately installed Reveal.js environment may also load `slides.md` with the separators declared in `presentation.yaml` and copy the `assets` directory beside it.
