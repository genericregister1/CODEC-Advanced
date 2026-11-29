---
id: S01-DOC-101
title: S01 Master Scenario State
type: scenario-master-state
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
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
| S01-ST-040 | syndicate | Day 11 | Radio application reached | i-OTO radio UI; approved Pi handoff remains to be rehearsed |
| S01-ST-050 | syndicate | Day 11 | `RPI-ROZ-CTRL` foothold established | Controlled AD reachability |
| S01-ST-060 | syndicate | Day 12 | First domain user validated | Credentialed AD enumeration |
| S01-ST-070 | syndicate | Day 12 | Radio-operator Windows context identified | `PLS-ROZ-01` stage |
| S01-ST-080 | syndicate | Day 12/13 | Approved physical ROZ/Elena domain-profile mailbox clue context | Cadre evidence review, no network event |
| S01-ST-090 | syndicate | Day 13 | Elena EML → Zuzana Matrika transition evidence accepted | Zuzana list/read/add in narrow inbox |
| S01-ST-100 | syndicate | Day 13/14 | Archive evidence corpus accessed | Mayor / `nina.d` / facility clues |
| S01-ST-110 | syndicate | Day 14 | `lucia.novakova` / Secretariat context | Read-only Matrika inbox; broader corpus separately evidenced |
| S01-ST-120 | syndicate | Day 14/15 | Mayor account/context reached | Delegated operations identity path |
| S01-ST-130 | syndicate | Day 14/15 | Controlled domain-impact path validated | Protected validation marker |
| S01-ST-140 | syndicate | Day 15 | Minimum evidence package accepted | Day-15 gate eligible |
| S01-ST-150 | combined-team | Day 15 | Final objective released | Combined-team non-AD access |
| S01-ST-160 | combined-team | Day 15/16 | Final-objective support delivered | Closeout/reporting |

## Protected gates

- Day 9 is a complete S01 pause.
- No mandatory Day-13 name-resolution event exists. Preserve prohibition on Pi-side Windows multicast shortcut, unauthorized management access and premature student disclosure.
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

## 27 November 2026 implementation reconciliation

State IDs ST010–ST160 remain unchanged. The mailbox file is already present in Elena's ordinary **domain** profile; the instructional `ST080/090` transition is a controlled evidence/release judgment, not a just-in-time injected EML. Current message-to-password match was waived/unverified. Any proposed automatic gating or alternate fall-forward requires a new owner-approved design. Day-9 and Day-15/16 gates retain their original authority.
