---
id: S01-DOC-020
title: S01 Student Release Control
type: scenario-student-release-control
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [S01, student-release, disclosure-control]
scenario: S01
---

# S01 Student Release Control

This directory contains source material that may become student-visible during S01. It is **not** included in the generic CODEC Advanced student export.

Student-facing scenario artifacts must:

- use `audience: [student]` or `[student, shared]` as appropriate;
- use `export: generated`;
- contain `scenario: S01`;
- be explicitly allowlisted in `release-manifest.yaml`; and
- pass scenario-export link and metadata safety checks.

Supported release modes are `baseline`, `scenario-start`, `scheduled`, `triggered`, `on-request`, and `syndicate-specific`.

The generator determines whether a requested artifact is eligible for packaging. Cadre decide whether the real scenario condition has been met and when/where the generated material is actually released.

No student artifacts are approved or enabled at this framework stage.
