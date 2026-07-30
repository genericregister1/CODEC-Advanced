---
id: DOC-111
title: Reveal.js Presentation Tools
type: presentation-tools
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
---
# Reveal.js Presentation Tools

## Install

```bash
cd 09-tools/presentations
npm install
```

The npm package supplies reveal.js. Python performs repository-specific validation and packaging.

## Validate

```bash
python validate_presentations.py
```

## Build

```bash
python build_presentations.py --profile app-import
python build_presentations.py --profile standalone-student
python build_presentations.py --profile standalone-cadre
```

Limit a build to one module with `--module M04`.

## Serve Locally

```bash
python -m http.server 8000 --directory ../../dist/presentations
```

External Markdown requires a local web server; generated standalone decks embed the Markdown but should still be served for consistent asset behavior.
