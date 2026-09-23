---
id: S01-DOC-020
title: S01 Student Release Control
type: scenario-student-release-control
status: validated
version: "1.0.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags:
- S01
- student-release
- disclosure-control
scenario: S01
---

# S01 Student Release Control

This directory contains the controlled source set for student-visible S01 material. It is not included in the generic CODEC Advanced student export.

Student-facing scenario artifacts must:

- use `audience: [student]` or `[student, shared]`;
- use `export: generated`;
- include `scenario: S01`;
- be explicitly allowlisted in `release-manifest.yaml`; and
- be released only by cadre under the approved scenario condition.

Supported release modes are `baseline`, `scenario-start`, `scheduled`, `triggered`, `on-request`, and `syndicate-specific`.

The generator determines whether an artifact is eligible for packaging. Cadre decide whether the real exercise condition has been met and when/where the generated material is delivered.


## Staged release warning

Baseline and scenario-start bundles may be exported by release mode. Scheduled and triggered scenario materials represent multiple delivery moments and may include items that are not safe for early release. For Day-9, Day-10, Day-15, closeout, VPS/CMS, final-objective, or other staged material, cadre should normally export by explicit artifact ID and release only the approved item for that moment.

## Current Pass 3 release model

Pass 3 establishes the first controlled student release set for S01:

- baseline evidence/reporting expectations;
- Day-7/Day-8 scenario-start material;
- scheduled pause/return/final-objective notices;
- triggered in-world web/CMS artifacts;
- on-request communication templates;
- syndicate-specific values for the Wi-Fi credential artifact; and
- reporting templates used throughout the scenario.

The full municipal archive corpus, final-objective device inventory, and tactical supported-element timing remain external/generated or later-release content unless explicitly allowlisted.

## Pass 4 correction

Wi-Fi/default-password email content is recovered from the assigned public CMS/VPS in the range. It is controlled in `artifacts/vps-cms-artifacts.md` and is not issued directly in the generated student release package.
