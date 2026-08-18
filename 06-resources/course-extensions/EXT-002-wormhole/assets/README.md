---
id: EXT-002-ASSETS
title: EXT-002 Magic Wormhole Assets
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
  - magic-wormhole
  - assets
extension: EXT-002-wormhole
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-002 — Magic Wormhole Assets

Use this directory for extension-specific static assets such as screenshots, approved example files, diagrams, and sanitized reference outputs.

## Student-Approved Assets

Only assets placed under this path may be exported to students:

```text
assets/approved-student-assets/
```

Student-approved assets must be benign, sanitized, and useful without exposing cadre-only setup, relay infrastructure, usage databases, code values, secrets, or solution sequencing.

## Non-Student Assets

Cadre-only assets may be stored elsewhere under `assets/` only when they are required for instructor preparation or validation. Mark their purpose clearly and do not rely on export tooling to make unsanitized material safe.

## Prohibited Asset Content

Do not store:

- real credentials, tokens, private keys, relay secrets, or usage databases;
- live public infrastructure details;
- real organization data;
- sensitive screenshots;
- unapproved binaries;
- uncontrolled packet captures; or
- files that imply public-system targeting.
