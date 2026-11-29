---
id: S01-DOC-109
title: S01-AP-004 — Initial AD Discovery and Archive Orientation
type: scenario-attack-path
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, attack-paths, pass2]
scenario: S01
---

# S01-AP-004 — Initial AD Discovery and Archive Orientation

## Control summary

Students use the default-domain-password clue to validate `dana.cutova` as a first normal domain identity, then build an AD/service/share picture.

## Starting condition

S01-ST-050 reached and default-password clue recovered.

## Student-visible observations

Accessible domain services through the Pi pivot, first user context, `PLS-KUL-01`, `Kultura` share, internal identities, and archive/service hints.

## Cadre-only truth

`dana.cutova` is low privilege and should not provide direct escalation. The purpose is credentialed enumeration and context building.

## Intended state transition

S01-ST-050 → S01-ST-060 → S01-ST-070.

## Evidence and reporting hooks

AD relationship notes, host/share map, evidence of disciplined distinction between confirmed access and hypothesis.

## Gates and negative controls

Privileged IT identities and the intended later Elena mailbox clue must not be disclosed to students prematurely; no mandatory Day-13 event remains.

## Intervention notes

If teams enumerate poorly, use RFI/contextual prompts that push toward business meaning and relationship mapping rather than credentials.

## 27 November 2026 implementation reconciliation

The first intended ordinary domain identity remains **dana.cutova** (sole default-password clue identity). `PLS-KUL-01` exposes the separate `Kultura_Podklady` SMB share; this is **not** server `Kultura`. Its image is deployed as `Fotografie/ked_robis_s_idiotmi.png`, not necessarily a byte-identical copy of the repository reference PNG. Dana/Elena domain identities can read via scoped Case B SMB; ordinary Andrej is denied. No special Dana Krištofíková fallback share was deployed.
