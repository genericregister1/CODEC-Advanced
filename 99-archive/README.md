---
id: DOC-120
title: Archive
type: archive-home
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
# Archive

The archive stores retained material that is no longer authoritative for active course delivery. It is cadre-only and excluded from student export.

## Archive Principles

- Archive only content with a documented reason.
- Do not use archived content as an active source of truth.
- Keep active drafts in their authoritative directory until they are validated, retired, deprecated, or migrated.
- Preserve historical context only when it supports auditability, migration review, or future reuse.
- Do not archive secrets, private keys, tokens, or unnecessary sensitive data.

## Archive Areas

| Directory | Purpose |
|---|---|
| `migration-staging/` | Temporary or historical material retained from migration work. |
| `deprecated-content/` | Content no longer recommended for active use. |
| `retired-content/` | Content intentionally removed from active delivery. |

## Recovery Rule

If archived content is needed again, copy it into the appropriate active area and re-run the normal authoring and validation lifecycle. Do not link active delivery directly to archived material.
