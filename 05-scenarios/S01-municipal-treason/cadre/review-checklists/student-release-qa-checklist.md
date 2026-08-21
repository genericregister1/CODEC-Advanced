---
id: S01-DOC-212
title: S01 Student Release QA Checklist
type: scenario-student-release-qa
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: 2026-08-21
tags:
- S01
- review
- student-release
- qa
scenario: S01
---

# S01 Student Release QA Checklist

This checklist verifies that generated scenario student packages match the intended release boundary.

## Manifest checks

- `student/release-manifest.yaml` parses correctly.
- `scenario_id` is `S01`.
- `scenario_version` matches the scenario manifest.
- Only intended artifacts are enabled.
- Restricted range/CMS artifacts are not released directly unless specifically intended as student package material.
- Student-facing Markdown uses `export: generated`.
- Cadre/range-control material uses `export: exclude`.

## Package checks

For each syndicate A/B/C and release mode:

- package builds successfully;
- generated home/index is accurate;
- only allowlisted files are included;
- links do not point to non-releasable notes;
- early packages do not contain hidden spoilers;
- on-request templates are usable and do not contain solution language;
- reporting templates support evidence discipline.

## Artifact checks

- VPS/CMS Wi-Fi credentials are recovered from range/CMS placement, not issued in the initial student package.
- Final objective artifacts remain gated until Day 15.
- Triggered materials are clear enough to support students after cadre release.
