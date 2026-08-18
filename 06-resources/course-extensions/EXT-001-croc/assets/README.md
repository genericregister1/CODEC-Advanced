---
id: EXT-001-ASSETS
title: EXT-001 croc Assets
type: course-extension-assets-index
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-14
tags:
  - course-extension
  - croc
  - assets
extension: EXT-001-croc
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-001 — croc Assets

Use this directory for extension-specific static assets such as screenshots, approved example files, diagrams, and sanitized reference outputs.

## Student-Approved Assets

Only assets placed under this path may be exported to students:

```text
assets/approved-student-assets/
```

Student-approved assets must be benign, sanitized, and useful without exposing cadre-only setup, credentials, relay infrastructure, screenshots with live code phrases, or solution sequencing.

## Non-Student Assets

Cadre-only assets may be stored elsewhere under `assets/` only when they are required for instructor preparation or validation. Mark their purpose clearly and do not rely on export tooling to make unsanitized material safe.

## Prohibited Asset Content

Do not store:

- real credentials, tokens, private keys, or relay passwords;
- live public infrastructure details;
- real organization data;
- sensitive screenshots;
- unapproved binaries;
- uncontrolled packet captures; or
- files that imply public-system targeting.
