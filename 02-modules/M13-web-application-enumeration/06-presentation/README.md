---
id: PRES-M13-README
title: M13 Presentation
type: presentation-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [presentation, revealjs, web-enumeration]
module: M13
---

# M13 Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

## Coverage

The deck supports a four-hour M13 block:

- LAB-05 boundary and evidence model;
- HTTP service and liveness validation;
- domain/subdomain concepts and legal public-scope demo controls;
- technology identification;
- Burp Suite application mapping;
- bounded endpoint discovery;
- optional screenshotting; and
- M13-to-M14 handoff packet.

## Run the Presentation

From the repository root, after the one-time Linux setup:

```bash
bash 09-tools/present.sh M13
```

The launcher rebuilds the cadre deck, starts a loopback-only server for this module, and opens the browser when a desktop session is available. Press `S` for speaker view and `Ctrl+C` in the terminal to stop. Use `--profile standalone-student` for a notes-free preview. See [[09-tools/presentations/README|Presentation Tools]] for setup, export and troubleshooting.

## Import Package

```bash
.venv/bin/python 09-tools/presentations/build_presentations.py --module M13 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.
