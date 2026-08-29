---
id: M07-ASSET-INDEX
title: M07 Assets
type: module-asset-index
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [m07, assets, demonstrations, exercise-files, export-control]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 Assets

This directory contains supporting material for **M07 — AD Post-Compromise Enumeration**. It supplements the six canonical module files; it does not replace their authority.

## Directory Model

| Directory | Purpose | Default audience | Standing student export |
|---|---|---|---|
| `exercise-files/` | Student-safe templates and output maps for evidence, ldapdomaindump, BloodHound, and M08 handoff | Student | Include when packaging module assets for students |
| `demonstrations/` | Sanitized instructor fallback excerpts, import notes, and demonstration support | Cadre | Exclude |
| `../06-presentation/assets/` | Reveal.js presentation-only diagrams and media | Presentation package | Controlled by presentation build |

## Handling Rules

- Do not add raw LAB-03 ldapdomaindump HTML/JSON/grep output to student-facing assets.
- Do not add full BloodHound ZIP/JSON datasets to student-facing assets.
- Use sanitized excerpts for fallback teaching.
- Keep real credentials, hashes, object solutions, and final attack paths outside this module source.
- Record whether an artifact is live student output or fallback material.

## Integration Checklist

- [ ] Confirm student-facing exercise files are safe for export.
- [ ] Confirm demonstration files remain cadre-only.
- [ ] Validate that no raw BloodHound path solution is embedded.
- [ ] Validate that no credential values are embedded.
- [ ] Validate every asset link from module files.
