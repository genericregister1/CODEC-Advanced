---
id: DOC-100
title: Templates
type: template-index
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: []
---
# Templates

Templates support consistent authoring across modules, presentations, course documents, program documents, assessments, scenarios, and reports. They are starting points, not authoritative content by themselves.

## Template Areas

| Directory | Purpose |
|---|---|
| `modules/` | Standard module document bodies. |
| `presentations/` | Reveal.js slide, README, and speaker-note scaffolds. |
| `course/` | Course document, objective, and cohort environment brief templates. |
| `program/` | Catalog, POI, and traceability scaffolds. |
| `assessments/` | Practical checkpoint and instructor-runbook scaffolds. |
| `scenarios/` | Scenario package scaffold guidance. |
| `reports/` | Evidence and after-action reporting templates. |

## Use Rules

- Treat every generated document as unreviewed until its owner completes normal validation.
- Replace placeholder identifiers, titles, owners, dates, objectives, and links.
- Confirm audience and export values before committing generated files.
- Do not use templates to bypass module, lab, scenario, or assessment validation.
- Keep template updates aligned with `AUTHORING-STANDARD.md`, `PRESENTATION-STANDARD.md`, and the repository validation tooling.

## Validation

Template files are validated for structure and authoring consistency. Generated documents still require their own lifecycle review.
