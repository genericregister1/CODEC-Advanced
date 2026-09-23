---
id: S01-DOC-101
title: S01 Master Scenario State
type: scenario-master-state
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
tags: [S01, state, attack-paths]
scenario: S01
---

# S01 Master Scenario State

## State model

Runtime state is tracked per syndicate unless explicitly declared as combined-team or global. A/B/C municipal AD environments never merge.

| State ID | Scope | Earliest window | Meaning | Primary unlock |
|---|---|---:|---|---|
| S01-ST-010 | syndicate | Day 8 | Public site and municipal terrain identified | Day-8 evidence package |
| S01-ST-020 | syndicate | Day 10 | CMS restricted content accessed | Wi-Fi credential and domain clue recovered |
| S01-ST-030 | syndicate | Day 10 | Team Wi-Fi credential validated | Day-11 Wi-Fi/radio path |
| S01-ST-040 | syndicate | Day 11 | Radio application reached | Maintenance panel and Pi transition |
| S01-ST-050 | syndicate | Day 11 | `RPI-ROZ-CTRL` foothold established | Controlled AD reachability |
| S01-ST-060 | syndicate | Day 12 | First domain user validated | Credentialed AD enumeration |
| S01-ST-070 | syndicate | Day 12 | Radio-operator Windows context identified | `PLS-ROZ-01` stage |
| S01-ST-080 | syndicate | Day 12/13 | Approved Windows-side observation position reached | Scoped name-resolution event may be armed |
| S01-ST-090 | syndicate | Day 13 | `zuzana.kustarova` transition material obtained | Narrow matrika/archive write access |
| S01-ST-100 | syndicate | Day 13/14 | Archive evidence corpus accessed | Mayor / `nina.d` / facility clues |
| S01-ST-110 | syndicate | Day 14 | `lucia.novakova` / broad archive stage reached | Broader registratura evidence |
| S01-ST-120 | syndicate | Day 14/15 | Mayor account/context reached | Delegated operations identity path |
| S01-ST-130 | syndicate | Day 14/15 | Controlled domain-impact path validated | Protected validation marker |
| S01-ST-140 | syndicate | Day 15 | Minimum evidence package accepted | Day-15 gate eligible |
| S01-ST-150 | combined-team | Day 15 | Final objective released | Combined-team non-AD access |
| S01-ST-160 | combined-team | Day 15/16 | Final-objective support delivered | Closeout/reporting |

## Protected gates

- Day 9 is a complete S01 pause.
- The scoped Windows-side name-resolution event cannot be armed from `RPI-ROZ-CTRL`.
- The Day-15 final objective cannot be released before chief instructor approval.
- Domain-impact proof must use the approved validation marker or a cadre-approved equivalent; arbitrary destructive proof is prohibited.

## Superseded state concepts

| Superseded concept | Replacement |
|---|---|
| Wi-Fi handshake/PSK cracking as required path | VPS/CMS-derived team credential |
| `RPI-ROZ-CTRL` as domain-joined Linux | Non-domain Linux controlled pivot |
| Mayor directly resets Domain Admin | Mayor controls non-protected delegated operations/service identity |
| A/B/C AD merge on Day 15 | AD stays isolated; final objective is shared |
| NTDS extraction as only success proof | Protected validation marker as primary proof |
