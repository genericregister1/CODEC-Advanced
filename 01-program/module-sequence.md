---
id: DOC-024
title: CODEC Advanced Module Sequence
type: module-sequence
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-19
tags: [modules, sequence, prerequisites, phase-2]
phase: course-wide
---

# CODEC Advanced Module Sequence

## Reference Progression

```mermaid
flowchart LR
  M00[M00 Course Introduction] --> M01[M01 Information Gathering]
  M01 --> M02[M02 File Transfers]
  M02 --> M03[M03 Scanning & Enumeration]
  M03 --> M04[M04 Exploitation Basics]
  M04 --> M05[M05 Active Directory Overview]
  M05 --> M06[M06 AD Initial Attack Vectors]
  M06 --> M07[M07 AD Post-Compromise Enumeration]
  M07 --> M08[M08 AD Post-Compromise Attacks]
  M08 --> M09[M09 AD Domain Compromise]
  M09 --> M10[M10 Additional AD Attacks]
  M10 --> M11[M11 Pivoting and Persistence]
  M11 --> M12[M12 Final Practical: Phase 1]
  M12 --> INTRO[Day 7 scenario introduction]
  INTRO --> P2S[Day 8 Phase 2 start]
  P2S --> P2O1[Initial planning and scenario activity]
  P2O1 --> PAUSE[Day 9 formal scenario pause]
  PAUSE --> M13[M13 Web Application Enumeration]
  M13 --> M14[M14 Common Web Vulnerabilities]
  M14 --> HANDOFF[Day 10 handoff preparation]
  HANDOFF --> P2O2[Days 10–16 scenario operations]
  P2O2 --> P2AAR[Day 16 Phase 2 AAR]
  P2AAR --> CLOSE[Day 17 course closeout and graduation]
```

M13 and M14 occur during the Phase 2 delivery window. They are not post-scenario modules and are not ordinary scenario injects. The reference schedule suspends scenario operations and student scenario-range access for Day 9, delivers both required modules and their practical work in LAB-05, preserves scenario state, and resumes scenario operations on Day 10.

## Reference Day Placement

| Day | Protected sequence | Primary purpose |
|---:|---|---|
| 1 | M00 | Course onboarding, Linux/networking revisit, Cyber Kill Chain, lab rules/setup, notes, screenshots, evidence, and reporting |
| 2 | M01 → M02 → M03 | Information gathering, file transfers, then scanning and enumeration |
| 3 | M04 → M05 → M06 | Exploitation basics, concise AD overview, then AD initial attack vectors |
| 4 | M07 → M08 | Post-compromise enumeration followed by post-compromise attacks |
| 5 | M09 → M10 → M11 | Domain compromise, additional AD attacks, controlled pivoting, persistence awareness, and LAB-03 final state |
| 6 | Planned stand-down | Rest/recovery; controlled activation only for approved recovery needs |
| 7 | M12 → scenario introduction | Individual final practical followed by a 45–60-minute scenario introduction |
| 8 | Phase 2 start | Detailed planning and initial scenario activity |
| 9 | Scenario-access suspension → M13 → M14 | Formal instructional pause, preserved scenario state, and Day 10 handoff preparation |
| 10–16 | Phase 2 operations | Scenario-controlled activity; Phase 2 AAR at the end of Day 16 |
| 17 | Course closeout | Course AAR, cleanup, feedback, equipment return, and graduation |

## Sequence Control

| Module / activity | Required prior capability | Control rationale |
|---|---|---|
| M00 | None | Establish authorization, scope, safety, Linux/networking baseline, Cyber Kill Chain framing, evidence, access, and course operating discipline before technical activity |
| M01 | M00 operating discipline | Information collection and communication support all later work |
| M02 | M00 operating discipline and workstation readiness; M01 research discipline is non-blocking for exact transfer values | Safe file handling and transfer capability supports later tools and evidence; instructors supply the approved source, destination, addresses, file identity, direction, and credentials for M02 |
| M03 | M00–M02 | Discovery and enumeration must precede vulnerability selection and exploitation |
| M04 | M03 | Students require identified hosts, services, and candidate vulnerabilities |
| M05 | M00–M04 foundation | Establish concise Active Directory concepts before domain attack workflows |
| M06 | M05 | Initial-access methods require basic AD, identity, authentication, and remote-access understanding |
| M07 | M06 or an instructor-provided authorized foothold | Post-compromise enumeration requires credentials, a session, or equivalent access |
| M08 | M07 | Post-compromise attacks depend on enumeration, relationships, privileges, and evidence |
| M09 | M07–M08 | Domain-compromise paths depend on post-compromise findings and controlled attack execution |
| M10 | M05–M09 | Vulnerability-based AD and Windows attacks require prior architecture, exploitation, and impact context |
| M11 | M06–M10 | Controlled reachability, Ligolo-ng pivoting, proxy/forwarding comparison, persistence awareness, cleanup, and restoration follow established foothold and post-compromise activity |
| M12 | Required M00–M11 core | Individual integration requires the complete Phase 1 operating model |
| Scenario introduction | M12 complete | Students receive context and syndicate assignments only after the individual practical |
| Phase 2 start | M12 complete and go/no-go approved | Scenario activity requires individual baseline capability and validated range readiness |
| M13 | Day 8 scenario context and initial activity | Web enumeration is introduced after students understand the scenario and encounter the web requirement |
| M14 | M13 | Vulnerability testing requires an enumerated application, technologies, requests, inputs, and attack surface |
| Phase 2 resume | M13 and M14 practical activity complete and preserved scenario state confirmed | Syndicates regain authorized scenario access on Day 10 and apply the new web capability within the approved scenario |

## Approved Adaptation Boundaries

The chief instructor may reorder or split blocks only when all prerequisites remain satisfied and the active POI records material changes.

### Normally Flexible

- Internal pacing and breaks may move within a day while the protected module order remains intact.
- M03 and M04 may use coordinated LAB-02 state across Days 2 and 3.
- Day 4 may use a controlled spillover of up to 30 minutes at the opening of Day 5 when M08 completion, evidence, or safe reset requires it.
- Additional integration, remediation, or evidence blocks may be inserted at a prerequisite-compatible point.
- Scenario-controlled operational blocks on Days 8 and 10–16 remain provisional until an approved scenario package defines them.
- The Day 9 pause may move only through a documented scenario-driven cohort adaptation approved by the chief instructor and scenario control.

### Fixed or Protected

- M00 owns the entire Day 1 onboarding and technical-baseline block.
- Day 2 follows M01 → M02 → M03. M01 remains the protected preceding activity for research and evidence discipline, but M02 and M03 do not depend on student-generated M01 target context; instructors provide the minimum approved transfer and scanning context when required.
- M04 follows M03; M05 and M06 then follow on Day 3.
- M07 precedes M08 on Day 4.
- M09 precedes M10 and M11 on Day 5.
- M10 is required; only separately identified enrichment may be reduced or omitted.
- Day 6 is a planned stand-down and may not be used for scope expansion.
- M12 follows the required M00–M11 core, remains an individual practical, and is limited to eight hours in the reference POI.
- Phase 2 operations do not begin before M12 and the delivery go/no-go decision.
- M13 precedes M14 during the formal instructional pause.
- Phase 2 AAR occurs by the end of Day 16; Day 17 is the course-level closeout day.

## Phase 2 Scenario Dependency

Every approved Phase 2 scenario must:

- support a Day 7 introduction and Day 8 operating start;
- include an authorized and technically suitable web application or web asset;
- permit students to encounter that capability during initial scenario activity;
- support the formal Day 9 pause without forcing the modules to depend on one fixed inject;
- preserve the web capability for post-instruction scenario application;
- support final activity, reporting, handback, and Phase 2 AAR by the end of Day 16; and
- coordinate with LAB-05 for both M13 enumeration and M14 vulnerability validation.

`S01-municipal-treason` is the current authored Phase 2 scenario package. Program documents continue to use the generic activity name **Phase 2 Integrated Scenario** unless they are specifically binding a cohort to S01 and its compatible range-contract and validation record.

## Module Workstream Placement Decisions

The following content questions are intentionally deferred to the relevant module-development chats and must not be silently resolved in the POI:

1. determine whether the Samba 2.2 / `trans2open` / Kioptrix exploit execution belongs in M03 or M04 after M03 performs vulnerability research;
2. introduce SMB enumeration in M03 and define the distinct domain-context revisit required in M07;
3. classify PlumHound and PingCastle as mandatory, enrichment, demonstration-only, or excluded in M07;
4. preserve the approved current-vulnerability selection model in M10 and avoid treating any static “recent CVE” list as authoritative;
5. constrain M11 persistence to instructor-directed awareness, reversible activity, cleanup, and restoration rather than unrestricted maintaining access; and
6. constrain M02 “evading detection” to controlled transfer-method awareness and authorized lab behavior rather than production-control evasion.

## Activity and Day Independence

Stable program activity identifiers remain unchanged when the calendar moves. Cohort execution identifiers may change with the active schedule. For example:

- stable activity: `P1-M04-LAB`;
- reference execution block: `P1-D03-B03`; and
- revised cohort execution block: `P1-D04-B02`.

The active POI records the relationship and the reason for material changes.
