---
id: S01-DOC-110
title: S01-AP-005 — Scoped Windows-Side Name-Resolution Opportunity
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

# S01-AP-005 — Scoped Windows-Side Name-Resolution Opportunity

## Control summary

After reaching the approved Windows-side position through `elena.blazkova` / `PLS-ROZ-01`, students can observe the deterministic `zuzana.kustarova` / `PLS-MAT-01` condition.

## Starting condition

S01-ST-070 reached; `stupid-colleagues.png`-style artifact supports `elena.blazkova` local-admin access on `PLS-ROZ-01`; approved Windows-side observation position established.

## Student-visible observations

A stage-gated name-resolution condition associated with automated mounting of a non-AD share from `PLS-MAT-01`.

## Cadre-only truth

The event is syndicate-local, Windows-side, and not visible from `RPI-ROZ-CTRL`. The obtained material is intentionally crackable inside lab assumptions and unlocks the matrika path.

## Intended state transition

S01-ST-080 → S01-ST-090.

## Evidence and reporting hooks

Evidence of correct stage, material obtained, and rationale linking `zuzana.kustarova` to narrow matrika/archive write access.

## Gates and negative controls

Global LLMNR/NBNS or early Pi-observed capture is a range defect or stop-work condition.

## Intervention notes

If the deterministic event fails, cadre/range master may trigger an approved manual backend operator event or use the `dana.kristofikova` alternate as controlled fail-forward.
