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

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module M13 --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

## Import Package

```bash
python build_presentations.py --module M13 --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.
