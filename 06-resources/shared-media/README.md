---
id: DOC-085
title: Shared Media
type: media-index
status: validated
version: "1.0.0"
owner: course-owner
audience: [student]
export: include
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: []
---
# Shared Media

Shared media contains reusable visual and presentation assets. Content here may be referenced by modules, presentations, resources, reports, and scenario material when it is confirmed to be safe for the intended audience.

## Directory Use

| Directory | Purpose |
|---|---|
| `branding/` | Course branding and visual identity assets. |
| `diagrams/` | Reusable diagrams confirmed for course use. |
| `screenshots/` | Sanitized screenshots approved for reuse. |
| `icons/` | Shared icons and small visual elements. |
| `reveal-theme/` | Course reveal.js theme assets. |

## Media Controls

- Do not store private keys, tokens, live credentials, or operational secrets in media assets.
- Sanitize screenshots before committing them.
- Keep student-safe and cadre-only images clearly separated by the document that references them.
- Prefer reusable diagrams over screenshots when the content is conceptual.
- Keep module-specific assets in the owning module unless they are intentionally shared.

## Export Behavior

This index is student-safe. Individual media assets inherit safety from the documents that reference or package them.
