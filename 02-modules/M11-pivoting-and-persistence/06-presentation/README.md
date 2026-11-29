---
id: PRES-M11-README
title: M11 Presentation
type: presentation-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [presentation, revealjs, pivoting, persistence-awareness]
module: M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

The presentation supports a two-hour module. Ligolo-ng is the required student-follow practical. Proxychains, portproxy, and persistence-awareness are instructor quick demonstrations or compressed discussion items as timing requires.

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M11
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M11 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.

## Delivery Notes

- Keep student-facing slides conceptual and boundary-focused.
- Keep exact live commands in the instructor guide and lab quick reference.
- Do not add persistence script content to slides.
- Use speaker notes for instructor-only timing and demo-control reminders.
