---
id: DOC-024
title: CODEC Advanced Module Sequence
type: module-sequence
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-07-31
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
  M10 --> M11[M11 Post Exploitation]
  M11 --> M12[M12 AD Full Mission Profile]
  M12 --> P2S[Phase 2 scenario start]
  P2S --> P2O1[Initial planning and scenario operations]
  P2O1 --> WEB[Scenario-relevant web capability encountered]
  WEB --> PAUSE[Scenario operations pause]
  PAUSE --> M13[M13 Web Application Enumeration]
  M13 --> M14[M14 Common Web Vulnerabilities]
  M14 --> RESUME[Scenario operations resume]
  RESUME --> P2O2[Adaptive syndicate operations and reporting]
  P2O2 --> CLOSE[Final report, briefing, and closeout]
```

M13 and M14 occur during the Phase 2 delivery window. They are not post-scenario modules and are not ordinary scenario injects. The chief instructor and scenario control pause scenario operations at an appropriate point, deliver both required modules and their practical work, then resume scenario operations.

## Sequence Control

| Module / activity | Required prior capability | Control rationale |
|---|---|---|
| M00 | None | Establish authorization, scope, safety, evidence, access, and course operating discipline before technical activity |
| M01 | M00 operating discipline | Information collection and communication support all later work |
| M02 | M00–M01 | Safe file handling and transfer capability supports later tools and evidence |
| M03 | M00–M02 | Discovery and enumeration must precede vulnerability selection and exploitation |
| M04 | M03 | Students require identified hosts, services, and candidate vulnerabilities |
| M05 | M00–M04 foundation | Establish Active Directory concepts before domain attack workflows |
| M06 | M05 | Initial-access methods require basic AD, identity, and authentication understanding |
| M07 | M06 or an instructor-provided authorized foothold | Post-compromise enumeration requires credentials, a session, or equivalent access |
| M08 | M07 | Post-compromise attacks depend on enumeration, relationships, privileges, and evidence |
| M09 | M07–M08 | Domain-compromise paths depend on post-compromise findings and controlled attack execution |
| M10 | M05–M09 | Vulnerability-based AD and Windows attacks require prior architecture, exploitation, and impact context |
| M11 | M06–M10 | Pivoting, cleanup, and restoration follow established foothold and post-compromise activity |
| M12 | Required M00–M11 core | Individual integration requires the complete Phase 1 operating model |
| Phase 2 start | M12 complete and go/no-go approved | Scenario activity requires individual baseline capability and validated range readiness |
| M13 | Initial Phase 2 planning and scenario-relevant web exposure | Web enumeration is introduced after students understand the scenario context and encounter the web capability |
| M14 | M13 | Vulnerability testing requires an enumerated application, technologies, requests, inputs, and attack surface |
| Phase 2 resume | M13 and M14 practical activity complete | Syndicates apply the new web capability within the approved scenario |

## Approved Adaptation Boundaries

The chief instructor may reorder or split modules when all prerequisites remain satisfied and the active POI records material changes.

### Normally Flexible

- M01 and M02 may be distributed across early instructional days.
- M03 and M04 may share a day or be separated according to LAB-02 readiness.
- M05 may be delivered immediately before M06 because it has a one-hour reference allocation.
- M08–M11 may be divided across multiple LAB-03 blocks when the attack path or lab reset model requires it.
- Additional integration, remediation, or evidence blocks may be inserted at any prerequisite-compatible point.
- The exact Phase 2 day for the M13/M14 pause is selected by the chief instructor and scenario control.

### Fixed or Protected

- M00 policy and safety baseline precedes offensive technical activity.
- M04 follows M03.
- M06 follows M05.
- M07 precedes M08–M11.
- M10 is required; only separately identified enrichment may be reduced or omitted.
- M12 follows the required M00–M11 core and remains an individual practical.
- Phase 2 does not begin before M12 and the delivery go/no-go decision.
- M13 precedes M14.
- Both M13 and M14 occur before scenario operations resume from the web instructional pause.

## Phase 2 Scenario Dependency

Every approved Phase 2 scenario must:

- include an authorized and technically suitable web application or web asset;
- permit students to encounter that capability after initial scenario orientation and activity;
- support a controlled pause without forcing the modules to depend on one fixed inject;
- preserve the web capability for post-instruction scenario application; and
- coordinate with the final authoritative M13/M14 technical environment once approved.

The current `S01-scenario-name` directory is a scaffold and is not referenced as an approved scenario. Program documents use the generic activity name **Phase 2 Integrated Scenario** until a scenario receives approval.

## Activity and Day Independence

Stable program activity identifiers remain unchanged when the calendar moves. Cohort execution identifiers may change with the active schedule. For example:

- stable activity: `P1-M04-LAB`;
- reference execution block: `P1-D04-B03`; and
- revised cohort execution block: `P1-D05-B02`.

The active POI records the relationship and the reason for material changes.
