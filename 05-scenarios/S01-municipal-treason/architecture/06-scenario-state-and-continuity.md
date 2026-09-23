---
id: S01-DOC-017
title: S01 Scenario State and Continuity
type: scenario-architecture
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
tags: [S01, architecture, state, continuity, recovery]
scenario: S01
---

# S01 — Scenario State and Continuity

## State model

S01 runtime state is maintained per syndicate until the explicit final-objective convergence gate. The range contract cares about **equivalent observable state**, not a specific snapshot/checkpoint technology.

State classes that must be preserved when material to progression include:

- public VPS/CMS filesystem/database/session/artifact state;
- team Wi-Fi credential/release state;
- radio application/controller state;
- internal host/AD/credential relationship state;
- scoped Windows-side Day-13 event readiness/consumption state;
- archive write/manager coordination state;
- support-element request/release state;
- archive/mayor/domain-impact validation state;
- team validation/evidence/telemetry state required for fairness and recovery; and
- final-objective access/state after convergence.

## Day-9 pause

Day 9 is mandatory:

- student S01 access is suspended;
- trigger/inject/progression processing is frozen;
- end-of-Day-8 state is preserved;
- M13/M14 run in LAB-05;
- Day 10 resumes the same operation from an equivalent preserved state.

Infrastructure may remain powered on, suspend, checkpoint, snapshot, or use another validated method. The requirement is state continuity and no student mutation during the pause.

## Logical recovery points

| Checkpoint | Required logical state |
|---|---|
| `CP-D08` | Day-8 public recon / terrain state; no Day-10 artifact release yet |
| `CP-D10` | team public-web progression plus recovered own Wi-Fi/default-credential hint state |
| `CP-D11` | team radio/Wi-Fi progression complete; Linux pivot ready; AD reachable without pre-provided domain credentials |
| `CP-D12` | deliberately limited regular-user / radio-operator Windows state; later scoped transition not yet consumed |
| `CP-D13` | scoped Windows credential-transition complete; narrow archive-write / support-request state prepared |
| `CP-D14` | archive/mayor/domain-impact state preserved; final-objective lead available according to timing |
| `CP-D15-PREMERGE` | A/B/C municipal states still isolated immediately before combined-team gate |
| `CP-D15-POSTMERGE` | combined-team entitlement to final objective active; municipal A/B/C AD remains isolated |

These are **logical state markers**. Deployment may map them to one or more technical checkpoint mechanisms.

## Recovery scopes

The implementation must support recovery of one service, one host, one public VPS, one syndicate enterprise, the shared-service plane, the final-objective environment, and the whole S01 range where required by delivery risk.

Qualitative course-side recovery objectives are:

- service/host recovery should fit within the active instructional block when technically practical;
- one-team recovery should not require resetting unaffected teams;
- shared-service recovery must restore correct A/B/C partitioning without leakage;
- final-objective recovery must not alter municipal AD state;
- whole-range recovery must use a coherent checkpoint generation rather than mixing incompatible states;
- any rollback beyond an approved logical checkpoint is a cadre/scenario-control decision.

Numeric RTO/RPO values and actual preservation technology are deployment-owned and are required for final range validation, not invented by the course repository.

## Day-15 convergence semantics

Convergence changes **student entitlement**, not municipal enterprise trust:

```text
Before gate:  A -> A only     B -> B only     C -> C only

Day-15 gate
       |
       v
Combined student team -> one shared final-objective non-AD LAN

A/B/C municipal AD instances remain isolated from one another and from the final LAN.
```
