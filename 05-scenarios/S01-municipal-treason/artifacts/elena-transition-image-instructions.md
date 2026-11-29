---
id: S01-DOC-204
title: Elena Transition Image Instructions
type: scenario-artifact-instructions
status: in-review
version: "1.0.1"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-11-29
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
- Actual accepted deployed filename: `ked_robis_s_idiotmi.png` (source asset is unchanged; live binary parity unverified)

## Placement

Place the image where a student using the first compromised normal domain user can plausibly find it:

- owner/context: `dana.cutova`;
- host context: `PLS-KUL-01` / Dana's workstation or associated share path;
- share context: dedicated `\\PLS-KUL-01\Kultura_Podklady\Fotografie\ked_robis_s_idiotmi.png` on Dana workstation; **not** central server `Kultura`;
- release window: after students obtain `dana.cutova` domain access and perform internal share/workstation discovery.

## Intended clue

The reference PNG contains the approved sticky-note-style **local** Elena credential clue. Its contents are controlled in the unchanged binary source asset and must not be duplicated as an assumed current domain credential.

This supports the `elena.blazkova` / `PLS-ROZ-01` step. It should not by itself reveal the complete AD path or domain-impact chain.

## Handling

The attached source image is approved as the current reference. If the password, filename, or visual details must change, regenerate the image and update this instruction file. Do not disclose the image in baseline or scenario-start student release packages.

## Validation

Cadre validation of the staged student progression requires evidence when students can show the found image, explain where it came from, and use the clue to progress toward the intended Elena/`PLS-ROZ-01` Windows-side position.

## 27 November 2026 implementation reconciliation

Original reference PNG SHA-256 `3a382040f6263f02a85b05cd92c9d54530562c394b130affaaae133f28e08d43` is **source-only**; no final deployed PNG bytes/hash were supplied. Scoped Case B SMB checks established share list/read for Dana and Elena domain identity, no add; Andrej normal denied. Local Elena ROZ admin context and ordinary Elena **domain** EML context are distinct stages.
