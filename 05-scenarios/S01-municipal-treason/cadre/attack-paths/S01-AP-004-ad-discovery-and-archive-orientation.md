---
id: S01-DOC-109
title: S01-AP-004 — Initial AD Discovery and Archive Orientation
type: scenario-attack-path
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

Privileged IT identities and Day-13 event should not be reachable prematurely.

## Intervention notes

If teams enumerate poorly, use RFI/contextual prompts that push toward business meaning and relationship mapping rather than credentials.
