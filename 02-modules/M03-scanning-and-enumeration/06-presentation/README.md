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

## Local Standalone Build

From the repository root:

```bash
cd 09-tools/presentations
npm install
python build_presentations.py --module M03 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

Open the generated M03 presentation through the local HTTP server. Do not open the generated HTML directly when browser security restrictions prevent asset loading.

## Student-Safe Standalone Build

```bash
cd 09-tools/presentations
python build_presentations.py --module M03 --profile standalone-student
```

## Application Import Package

```bash
cd 09-tools/presentations
python build_presentations.py --module M03 --profile app-import
```

The generated ZIP is written under `dist/presentations/app-import`. Generated `dist/` files are non-authoritative and must not be edited manually.

## Delivery Controls

- Confirm slide IDs and speaker-note headings remain aligned.
- Use the prepared output assets when live scanning is unavailable.
- Do not add exploit commands or credentials to student slides.
- Keep the TCP/8080 custom-flag command in speaker-led context and restate its narrow authorization.
- Use appendix slides only after the required concept chain is complete or where the practical requires the demonstration.
