---
id: EXT-005-ASSETS
title: EXT-005 Password Spraying Assets
type: course-extension-assets-index
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [course-extension, password-spraying, active-directory, authentication, sensitive, assets]
extension: EXT-005-password-spraying
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# EXT-005 — Password Spraying Assets

Use this directory for extension-specific static assets such as screenshots, approved example files, diagrams, sanitized reference outputs, and reviewer-approved supporting material.

## Student-Approved Assets

Only assets placed under this path may be exported to students:

```text
assets/approved-student-assets/
```

Student-approved assets must be benign, sanitized, useful without cadre-only setup, and aligned with the extension's student execution boundary.

## Non-Student Assets

Cadre-only assets may be stored elsewhere under `assets/` only when they are required for instructor preparation, validation, or review. Mark their purpose clearly and do not rely on export tooling to make unsanitized material safe.

## Prohibited Asset Content

Do not store:

- real credentials, tokens, private keys, hashes, or authentication material;
- real organization data, customer data, or personal data;
- sensitive screenshots that expose secrets or identities;
- unapproved binaries or uncontrolled archives;
- uncontrolled packet captures or telemetry exports;
- public-system targeting values; or
- environment details that should remain cadre-only.
