---
id: S01-DOC-204
title: Elena Transition Image Instructions
type: scenario-artifact-instructions
status: validated
version: "1.0.0"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags:
- S01
- artifacts
- elena
- image
- placement
scenario: S01
---

# Elena Transition Image Instructions

This file controls the `stupid-colleagues.png` artifact used to support the transition toward `elena.blazkova` and `PLS-ROZ-01`.

## Source asset

- Repository reference asset: `artifacts/source-assets/stupid-colleagues.png`
- English repository filename: `stupid-colleagues.png`
- Suggested localized deployed filename: `hlupi-kolegovia.png`

## Placement

Place the image where a student using the first compromised normal domain user can plausibly find it:

- owner/context: `dana.cutova`;
- host context: `PLS-KUL-01` / Dana's workstation or associated share path;
- share context: limited Kultura/Dana-accessible SMB location;
- release window: after students obtain `dana.cutova` domain access and perform internal share/workstation discovery.

## Intended clue

The image contains a visible sticky-note-style password reference:

```text
Pliesovce2026!
```

This supports the `elena.blazkova` / `PLS-ROZ-01` step. It should not by itself reveal the complete AD path or domain-impact chain.

## Handling

The attached source image is approved as the current reference. If the password, filename, or visual details must change, regenerate the image and update this instruction file. Do not disclose the image in baseline or scenario-start student release packages.

## Validation

Cadre validation is satisfied when students can show the found image, explain where it came from, and use the clue to progress toward the intended Elena/`PLS-ROZ-01` Windows-side position.
