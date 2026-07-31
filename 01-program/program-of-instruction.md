---
id: POI-001
title: CODEC Advanced Program of Instruction
type: program-of-instruction
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: generated
last_reviewed: 2026-07-31
tags: [poi, schedule, cohort-control, delivery]
course_version: "0.9.0"
poi_mode: reference
cohort_id: REFERENCE-BASELINE
start_date:
end_date:
chief_instructor: TBD-on-delivery-branch
hosting_organization: TBD-on-delivery-branch
timezone: TBD-on-delivery-branch
reference_delivery_days: 18
reference_phase_2_days: 8
---

# CODEC Advanced Program of Instruction

## Authority and Use

This file is the fully populated **reference POI** for the main branch. It defines the approved relative-day schedule, milestones, stable activities, prerequisites, nominal planning durations, and adaptation controls for CODEC Advanced version `0.9.0`.

For an active delivery, cadre create a delivery branch and convert this reference into the **cohort operating POI** by adding calendar dates, start times, instructors, locations, lab/range versions, scenario selection, accepted adaptations, and revision history. The cohort operating POI becomes authoritative for that delivery.

> [!danger] Do not operate from an unactivated reference POI
> Student delivery requires a populated cohort activation record, approved scenario and technical environments, validated labs and range, confirmed staffing, generated student package, and a documented go/no-go decision.

## Cohort Activation Record

Complete this table on the delivery branch.

| Field | Cohort value |
|---|---|
| Cohort identifier | `TBD` |
| Course version | `0.9.0` reference; replace with approved delivery version |
| Delivery branch | `TBD` |
| Source commit | `TBD` |
| Hosting organization | `TBD` |
| Delivery location | `TBD` |
| Time zone | `TBD` |
| Start date | `TBD` |
| End date | `TBD` |
| Daily start baseline | `TBD` |
| Chief instructor | `TBD` |
| Range master | `TBD` |
| Backend lead | `TBD` |
| Assessment coordinator | `TBD` |
| Scenario control lead | `TBD` |
| Student count | `TBD` |
| Syndicate structure | `TBD` |
| Selected Phase 2 duration | 7, 8, or 9 days |
| Selected scenario | `TBD`; must be approved |
| M13/M14 technical environment | `TBD`; must be approved before production delivery |
| Go/no-go record | `TBD` |
| Student export build identifier | `TBD` |

## Reference Delivery Structure

| Segment | Scheduled days | Net planned content | Control |
|---|---:|---:|---|
| M00–M11 instruction and practice | 9 | 38 module hours plus integration, lab consolidation, remediation, and evidence activity | Prerequisite-preserving adaptation permitted |
| M12 individual final practical | 1 | 8–10 hours | Full individual day in LAB-04 |
| Phase 2 Integrated Scenario | 8 | Multi-day scenario operations plus 4 hours M13 and 4 hours M14 during an instructional pause | Approved range is 7–9 days |
| **Reference total** | **18** | Approximately three intensive weeks | Cohort calendar controlled on delivery branch |

Module planning durations exclude prior-day recap, breaks, daily closeout, next-day cadre coordination, and cross-module integration blocks. Normal scheduled days may run approximately 8–10 hours.

## Activity Identifier Model

- **Stable activity IDs** describe the controlled program activity and remain unchanged when the calendar moves, for example `P1-M04-LAB` or `P2-M13-01`.
- **Execution block IDs** describe placement in this reference schedule, for example `P1-D04-B03`.
- The delivery branch may change execution block IDs while retaining the stable activity ID and recording material changes in the revision log.
- Repeating activities such as `P2-OPS` and `P2-REPORT` may appear in multiple execution blocks.

## Fixed Milestones

| Milestone | Reference point | Cohort date | Readiness authority | Status / notes |
|---|---|---|---|---|
| M00 operating baseline complete | End of Day 1 | `TBD` | Chief instructor | Required before continued offensive activity |
| M00–M11 core complete | End of Day 9 | `TBD` | Chief instructor and module leads | Required before M12 |
| M12 go/no-go | Before Day 10 | `TBD` | Chief instructor and range master | LAB-04 must be reset and validated |
| M12 complete | End of Day 10 | `TBD` | Chief instructor | Required attendance and evidence submission |
| Phase 2 go/no-go | Before Day 11 | `TBD` | Chief instructor, range master, scenario control | Range, scenario, staffing, syndicates, and communications validated |
| M13/M14 pause readiness | Before selected pause | `TBD` | Chief instructor, scenario control, module leads | Web environment must be available and isolated |
| Phase 2 close | Day 18 reference | `TBD` | Chief instructor and scenario control | Final report, briefing, observations, and handback complete |
| Graduation / administrative closeout | After instructional close | `TBD` | Hosting organization and chief instructor | Administrative time is not instructional time |

# Reference Schedule

## Phase 1 — M00 to M11

### Day 01 — Course Baseline and Information Discipline

**Daily intent:** Establish authorization, safety, evidence, access, course navigation, and the information-management foundation.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D01-B01` | `P1-M00-01` | 1.0 h | Course opening, access, administrative checks | Confirm access, student identifiers, support routes, and delivery expectations | Classroom systems | First day replaces prior-day recap |
| `P1-D01-B02` | `P1-M00-01` | 1.5 h | Authorization, scope, rules, safety, and stop-work | Explain and apply the operating boundary before technical activity | Classroom | Use cohort-specific policy and ROE additions |
| `P1-D01-B03` | `P1-M00-01` | 1.0 h | Evidence, credentials, controlled material, cleanup, and reporting | Establish minimum traceability and handling practices | Classroom platform / file share | Validate submission route |
| `P1-D01-B04` | `P1-M00-01` | 0.5 h | Workstation and repository navigation | Confirm approved tools, notes, student package, and lab access model | Student workstation | Resolve access blockers |
| `P1-D01-B05` | `P1-M01-01` | 2.0 h | Information gathering | Explain collection requirements, source validation, note structure, assumptions, and concise communication | Classroom / approved research | May split around practical examples |
| `P1-D01-B06` | `P1-INT-01` | 0.75 h | Information and evidence setup exercise | Students establish note/evidence structure and produce a short validated information record | Classroom platform | Reinforces CO-01 and CO-02 |
| `P1-D01-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Review operating baseline, unresolved access issues, evidence location, and Day 2 preparation | Classroom | Minimum 10 minutes; 15 minutes planned |

### Day 02 — File Transfers and Early Workflow Integration

**Daily intent:** Develop safe cross-platform transfer capability and integrate information/evidence discipline.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D02-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct scope, evidence, and information workflow | Classroom | Resolve blockers before transfer activity |
| `P1-D02-B02` | `P1-M02-01` | 1.0 h | Transfer methods, selection, risk, and integrity | Explain cross-platform choices and operational safeguards | Classroom / LAB-01 | Confirm approved services and ports |
| `P1-D02-B03` | `P1-M02-LAB` | 2.0 h | File-transfer demonstration and practice | Configure, transfer, verify integrity, troubleshoot, and remove temporary services | LAB-01 | LAB-01 validated; alternative output prepared |
| `P1-D02-B04` | `P1-INT-01` | 2.0 h | Independent transfer challenge | Select methods for different source/destination constraints and record evidence | LAB-01 | May provide progressive hints |
| `P1-D02-B05` | `P1-INT-01` | 1.5 h | Information-to-action exercise | Validate source information, acquire an approved file, verify it, and communicate outcome | LAB-01 / classroom platform | Reinforces CO-01 to CO-03 |
| `P1-D02-B06` | `P1-INT-01` | 0.75 h | Evidence and troubleshooting debrief | Compare methods, failures, exposure, integrity, and cleanup | Classroom | Capture recurring technical issues |
| `P1-D02-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm evidence and LAB-01 final state | LAB-01 / classroom | Prepare LAB-02 |

### Day 03 — Scanning and Enumeration

**Daily intent:** Build an independent network discovery, scanning, service-enumeration, prioritization, and evidence workflow.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D03-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Re-attack transfer decisions and evidence standards | Classroom |  |
| `P1-D03-B02` | `P1-M03-01` | 1.5 h | Discovery and scanning model | Explain scope conversion, host discovery, TCP/UDP scanning, service/version detection, rate/impact, and record structure | Classroom / LAB-02 | Validate example output |
| `P1-D03-B03` | `P1-M03-LAB` | 2.5 h | Scanning and targeted enumeration | Demonstration, guided practice, and immediate-feedback checks | LAB-02 | Targets and expected services validated |
| `P1-D03-B04` | `P1-INT-01` | 2.5 h | Independent enumeration activity | Build an accurate host/service inventory and prioritize targets | LAB-02 | Observe scope, completeness, and interpretation |
| `P1-D03-B05` | `P1-INT-01` | 0.75 h | Findings and prioritization debrief | Distinguish observed facts, hypotheses, and next actions | Classroom | Preserve output for M04 |
| `P1-D03-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm evidence, target final state, and M04 prerequisites | LAB-02 |  |

### Day 04 — Exploitation Basics

**Daily intent:** Move from validated enumeration to controlled vulnerability selection, manual and framework-assisted exploitation, troubleshooting, and impact evidence.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D04-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct an enumeration-to-prioritization decision | Classroom |  |
| `P1-D04-B02` | `P1-M04-01` | 1.0 h | Exploitation model and payload decisions | Establish vulnerability validation, exploit selection, shell types, evidence, stop conditions, and troubleshooting | Classroom / LAB-02 | Demonstrations rehearsed within 2 days |
| `P1-D04-B03` | `P1-M04-LAB` | 2.0 h | Manual and framework-assisted exploitation | Demonstrate and repeat approved workflows | LAB-02 | Primary and fallback demonstrations ready |
| `P1-D04-B04` | `P1-INT-01` | 3.0 h | Independent exploitation and troubleshooting | Select, execute, validate, troubleshoot, and document the assigned target workflow | LAB-02 | Progressive support; record material assistance |
| `P1-D04-B05` | `P1-INT-01` | 1.0 h | Exploitation debrief and defensive context | Compare methods, failures, payload behavior, impact, evidence, and cleanup | Classroom | Confirm LAB-02 final state |
| `P1-D04-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Resolve gaps before Active Directory progression | Classroom |  |

### Day 05 — Active Directory Foundations and Initial Access

**Daily intent:** Establish the AD mental model and begin authorized initial-access workflows in LAB-03.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D05-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Connect exploitation principles to domain environments | Classroom |  |
| `P1-D05-B02` | `P1-M05-01` | 1.0 h | Active Directory overview | Explain forests, domains, OUs, identities, authentication, authorization, groups, computers, and relationships | Classroom | No dedicated lab; later recognition in LAB-03 |
| `P1-D05-B03` | `P1-M06-01` | 1.0 h | AD initial-access conditions and safeguards | Explain poisoning, relay, credential capture, remote compromise, scope, and credential handling | Classroom / LAB-03 | Validate network conditions |
| `P1-D05-B04` | `P1-M06-LAB` | 2.0 h | Initial-access demonstration and guided practice | Execute authorized techniques and validate identity/privilege | LAB-03 | Reset checkpoints confirmed |
| `P1-D05-B05` | `P1-INT-01` | 2.5 h | Independent initial-access exercise | Select an applicable method, capture evidence, establish authorized access, and document limitations | LAB-03 | Monitor network stability and credential handling |
| `P1-D05-B06` | `P1-INT-01` | 0.5 h | AD model and access debrief | Connect observed behavior to AD and authentication concepts | Classroom |  |
| `P1-D05-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm LAB-03 state and foothold assumptions for M07 | LAB-03 |  |

### Day 06 — AD Post-Compromise Enumeration

**Daily intent:** Enumerate domain and host relationships after compromise and convert evidence into prioritized attack paths.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D06-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct initial-access conditions, identity, privilege, and evidence | Classroom |  |
| `P1-D06-B02` | `P1-M07-01` | 1.5 h | Post-compromise enumeration model | Explain domain objects, permissions, sessions, services, shares, credentials, and attack-path questions | Classroom / LAB-03 | Confirm authorized foothold |
| `P1-D06-B03` | `P1-M07-LAB` | 3.5 h | Demonstration, guided, and referenced enumeration | Collect and interpret AD and host data using approved methods | LAB-03 | Validate tool compatibility and output |
| `P1-D06-B04` | `P1-INT-01` | 2.0 h | Attack-path analysis exercise | Correlate findings, distinguish facts from hypotheses, and prioritize next actions | LAB-03 / classroom | Evidence and reporting lead practice |
| `P1-D06-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Preserve required evidence and confirm next-day starting state | LAB-03 |  |

### Day 07 — AD Post-Compromise Attacks and Domain-Compromise Progression

**Daily intent:** Execute controlled post-compromise techniques and begin domain-compromise analysis.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D07-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Defend one prioritized attack path with supporting evidence | Classroom |  |
| `P1-D07-B02` | `P1-M08-01` | 1.5 h | Post-compromise attack conditions and decisions | Establish credential use, privilege abuse, lateral movement, attack paths, safeguards, and evidence | Classroom / LAB-03 |  |
| `P1-D07-B03` | `P1-M08-LAB` | 3.5 h | Controlled post-compromise attacks | Demonstration, guided practice, and referenced execution | LAB-03 | Reset plan confirmed |
| `P1-D07-B04` | `P1-M09-01` | 1.0 h | Domain-compromise concepts and controlled impact | Introduce privileged paths, credential material, validation, reversible persistence, and restoration | Classroom / LAB-03 | High-risk actions expressly controlled |
| `P1-D07-B05` | `P1-M09-LAB` | 1.0 h | Initial domain-compromise demonstration | Begin controlled workflow and evidence capture | LAB-03 | May continue on Day 8 |
| `P1-D07-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm lab checkpoint and credential/evidence handling | LAB-03 |  |

### Day 08 — Domain Compromise, Required M10 Core, and Post Exploitation

**Daily intent:** Complete the domain-compromise workflow, cover required vulnerability-based attacks, and establish pivoting, cleanup, and restoration principles.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D08-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct attack path, privileged impact, and stop conditions | Classroom |  |
| `P1-D08-B02` | `P1-M09-01` | 0.5 h | Domain-compromise decision model | Complete concept instruction and restoration controls | Classroom | M09 total reaches 4 h with lab blocks |
| `P1-D08-B03` | `P1-M09-LAB` | 1.5 h | Domain-compromise validation | Complete controlled practical workflow and verify impact/final state | LAB-03 |  |
| `P1-D08-B04` | `P1-M10-01` | 0.75 h | Vulnerability-based AD and Windows attacks | Explain conditions, impact, risk, and distinction from credential/configuration abuse | Classroom / LAB-03 | Mandatory core; enrichment separately identified |
| `P1-D08-B05` | `P1-M10-LAB` | 1.25 h | Controlled M10 demonstration/practice | Execute approved examples at risk-appropriate guidance level | LAB-03 | Required core cannot be omitted |
| `P1-D08-B06` | `P1-M11-01` | 0.75 h | Pivoting, cleanup, and restoration concepts | Establish when and why to pivot; evidence-preserving cleanup and final-state model | Classroom / LAB-03 |  |
| `P1-D08-B07` | `P1-M11-LAB` | 1.25 h | Pivoting and directed final-state practice | Configure and validate an approved pivot, then document cleanup/restoration actions | LAB-03 |  |
| `P1-D08-B08` | `P1-INT-01` | 0.75 h | Integrated AD debrief | Compare technique classes, impact, evidence, and reset requirements | Classroom |  |
| `P1-D08-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Identify gaps for Day 9 integration | Classroom |  |

### Day 09 — Phase 1 Integration, Remediation, and M12 Readiness

**Daily intent:** Consolidate M00–M11 into an end-to-end workflow and prepare students, cadre, evidence routes, and LAB-04 for M12.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D09-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct an end-to-end AD workflow and identify decision points | Classroom |  |
| `P1-D09-B02` | `P1-INT-01` | 3.0 h | Integrated AD rehearsal | Students plan and execute a bounded multi-stage workflow using references | LAB-03 | No new objective content; reinforce M00–M11 |
| `P1-D09-B03` | `P1-INT-01` | 1.5 h | Evidence and attack-path workshop | Convert actions and findings into a concise evidence report and attack path | Classroom platform | Use M12 submission model |
| `P1-D09-B04` | `P1-INT-01` | 1.5 h | Targeted remediation / alternative practice | Address observed gaps without introducing unapproved M12 solutions | LAB-03 / classroom | Chief instructor prioritizes cohort needs |
| `P1-D09-B05` | `P1-M12-PREP` | 1.0 h | M12 brief, conditions, tools, evidence, and stop criteria | Confirm individual operating conditions and submission route | Classroom | Do not disclose practical solution path |
| `P1-D09-B06` | `P1-M12-PREP` | 0.5 h | Workstation and LAB-04 readiness confirmation | Validate student access and preserve clean start state | LAB-04 / workstations | Range master records readiness |
| `P1-D09-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm M12 go/no-go actions and student readiness | Classroom |  |

## Phase 1 Final Individual Practical

### Day 10 — M12 AD Full Mission Profile

**Daily intent:** Independently execute and document an end-to-end Active Directory assessment workflow in LAB-04.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D10-B01` | `P1-M12-FP` | 0.25 h | Practical issue and scope confirmation | Confirm assigned environment, evidence route, allowed resources, stop conditions, and support model | Classroom / LAB-04 | No prior-day recap beyond practical readiness |
| `P1-D10-B02` | `P1-M12-FP` | 7.5–9.0 h | Individual full mission profile | Plan, discover, gain access, enumerate, identify attack paths, execute, validate, adapt, and document | LAB-04 | Students work individually; material assistance recorded qualitatively |
| `P1-D10-B03` | `P1-M12-FP` | 0.5 h | Evidence submission and final-state confirmation | Submit required Markdown evidence and confirm cleanup/reset direction | LAB-04 / classroom platform | Verify receipt before release |
| `P1-D10-B99` | `P1-M12-FP` | 0.25 h | Practical closeout | Capture immediate observations and communicate Phase 2 preparation | Classroom | Formal student outcome not announced until completion process |

## Phase 2 — Integrated Scenario Exercise

### Syndicate Baseline

- Create at least two cadre-assigned syndicates.
- Prefer three syndicates when staffing and range design support them.
- For ten students, use approximately `3 / 3 / 4` as the preferred structure; `5 / 5` is an approved fallback.
- Balance technical capability, language support, experience, communication, and working dynamics.
- Assign one cadre coordinator to each syndicate.
- Record syndicate membership and coordinator assignments in the cohort POI or access-controlled supporting record.

### Day 11 — Phase 2 Start, Syndicate Formation, and Initial Operations

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D01-B01` | `P2-START` | 0.5 h | Phase 1 transition and readiness confirmation | Confirm M12 completion, range access, communications, and no-go issues | Classroom / range | Phase 2 go/no-go recorded |
| `P2-D01-B02` | `P2-START` | 1.0 h | Scenario brief, scope, ROE, reporting, and supporting elements | Establish mission context and controlled operating boundary | Classroom / range | Use approved student brief only |
| `P2-D01-B03` | `P2-START` | 1.0 h | Syndicate assignment and internal organization | Assign balanced seats, cadre coordinators, roles, shifts, handovers, and evidence responsibility | Classroom | Cadre, not students, controls assignment |
| `P2-D01-B04` | `P2-START` | 2.0 h | Initial planning and information requirements | Build syndicate plan, priorities, requests, deconfliction, and evidence structure | Range collaboration platform | Scenario control available |
| `P2-D01-B05` | `P2-OPS` | 2.5 h | Initial authorized operations | Begin discovery, validation, information collection, and coordination | Phase 2 range | Observe operating discipline |
| `P2-D01-B98` | `P2-REPORT` | 0.5 h | Daily report and coordination update | Submit activity, findings, blockers, priorities, and requests | Approved platform | Reporting cycle may align to exercise battle rhythm |
| `P2-D01-B99` | `P2-DAILY-CLOSE` | 0.25 h | Cadre/syndicate closeout | Confirm handover, rest, evidence, and next-cycle priorities | Range / classroom | Range may remain available continuously |

### Day 12 — Scenario Operations and Adaptive Planning

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D02-B01` | `P2-DAILY-RECAP` | 0.25 h | Operational recap and handover review | Reconstruct evidence, unresolved hypotheses, requests, and priorities | Range |  |
| `P2-D02-B02` | `P2-OPS` | 3.0 h | Syndicate operations cycle 1 | Continue discovery, access, enumeration, attack-path development, and coordination | Phase 2 range | Cadre coordinators observe without replacing decisions |
| `P2-D02-B03` | `P2-OPS` | 1.0 h | Mid-cycle assessment and replan | Compare evidence to objectives and revise priorities | Range / collaboration platform |  |
| `P2-D02-B04` | `P2-OPS` | 2.5 h | Syndicate operations cycle 2 | Execute revised plan and integrate supporting information/effects | Phase 2 range |  |
| `P2-D02-B98` | `P2-REPORT` | 0.75 h | Daily report and coordination | Update action log, findings, intelligence, blockers, priorities, and requests | Approved platform |  |
| `P2-D02-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm handover, evidence, and rest plan | Range |  |

### Day 13 — Scenario Operations and M13 Instructional Pause

**Control:** Scenario operations continue initially. When students encounter the planned web capability, scenario control pauses normal operations and the instructional block begins.

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D03-B01` | `P2-DAILY-RECAP` | 0.25 h | Operational recap | Confirm current plan, evidence, and conditions for the planned web encounter | Range | Do not artificially disclose the web solution path |
| `P2-D03-B02` | `P2-OPS` | 2.5 h | Scenario operations | Continue authorized activity until the scenario-relevant web capability is recognized | Phase 2 range | Exact timing scenario-controlled |
| `P2-D03-B03` | `P2-WEB-PAUSE` | 0.25 h | Scenario operations pause and transition | Freeze or hand over scenario activity, preserve evidence, and establish the instructional boundary | Range / classroom | Scenario remains in the Phase 2 delivery window |
| `P2-D03-B04` | `P2-M13-01` | 4.0 h | M13 — Web Application Enumeration | Explanation, demonstration, guided/referenced practice, proxy use, validation, evidence, and debrief | `TBD` approved web environment | M13 environment and fallback validated before delivery |
| `P2-D03-B98` | `P2-REPORT` | 0.5 h | Pause-status report / learning integration | Record web capability, validated observations, blockers, and planned application | Approved platform | Scenario operations remain paused unless chief instructor directs otherwise |
| `P2-D03-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm M13 evidence and M14 readiness | Classroom / web environment |  |

### Day 14 — M14 Instructional Pause and Scenario Resume

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D04-B01` | `P2-DAILY-RECAP` | 0.25 h | M13 recap | Reconstruct application mapping, requests/responses, inputs, technologies, and attack surface | Classroom / web environment |  |
| `P2-D04-B02` | `P2-M14-01` | 4.0 h | M14 — Find & Exploit Common Web Vulnerabilities | Explanation, demonstration, guided/referenced testing, safe impact validation, evidence, and debrief | `TBD` approved web environment | Validate all examples and stop conditions |
| `P2-D04-B03` | `P2-WEB-RESUME` | 0.25 h | Scenario resume brief | Restore operational context, confirm ROE, and transfer web findings into syndicate plans | Range | Scenario control confirms current state |
| `P2-D04-B04` | `P2-OPS` | 2.5 h | Scenario application cycle | Apply M13/M14 capability against authorized scenario-relevant web assets and integrate results | Phase 2 range | Web activity remains scope-controlled |
| `P2-D04-B98` | `P2-REPORT` | 0.5 h | Daily report and coordination | Report confirmed web findings, impact, intelligence, blockers, and next actions | Approved platform |  |
| `P2-D04-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm evidence, handover, and post-pause priorities | Range |  |

### Day 15 — Integrated Scenario Operations

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D05-B01` | `P2-DAILY-RECAP` | 0.25 h | Operational recap | Rebuild current attack paths and coordinated objectives | Range |  |
| `P2-D05-B02` | `P2-OPS` | 3.0 h | Operations cycle 1 | Execute prioritized network, host, web, and AD activity | Phase 2 range |  |
| `P2-D05-B03` | `P2-OPS` | 1.0 h | Coordination and replan | Integrate supporting information, access, or effects | Range / coordination channels |  |
| `P2-D05-B04` | `P2-OPS` | 2.5 h | Operations cycle 2 | Adapt and continue toward scenario objectives | Phase 2 range |  |
| `P2-D05-B98` | `P2-REPORT` | 0.75 h | Daily report and coordination | Submit action log update and requests | Approved platform |  |
| `P2-D05-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm handover and rest | Range |  |

### Day 16 — Integrated Effects, Evidence, and Adaptation

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D06-B01` | `P2-DAILY-RECAP` | 0.25 h | Operational recap | Validate current evidence, hypotheses, and gaps | Range |  |
| `P2-D06-B02` | `P2-OPS` | 3.0 h | Operations cycle 1 | Advance attack paths and collect operationally relevant information | Phase 2 range |  |
| `P2-D06-B03` | `P2-OPS` | 1.0 h | Evidence and intelligence review | Correlate technical findings, confidence, significance, and reporting needs | Range / platform |  |
| `P2-D06-B04` | `P2-OPS` | 2.5 h | Operations cycle 2 | Request/incorporate approved support and adapt the technical plan | Phase 2 range |  |
| `P2-D06-B98` | `P2-REPORT` | 0.75 h | Daily report and coordination | Submit validated findings, effects, blockers, and priorities | Approved platform |  |
| `P2-D06-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm handover, evidence, and cleanup requirements | Range |  |

### Day 17 — Final Operational Cycle and Report Development

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D07-B01` | `P2-DAILY-RECAP` | 0.25 h | Operational recap | Identify final objectives, evidence gaps, and stop conditions | Range |  |
| `P2-D07-B02` | `P2-OPS` | 3.5 h | Final major operations cycle | Pursue remaining authorized objectives and validate highest compromise/effect | Phase 2 range | Scenario control manages end-state conditions |
| `P2-D07-B03` | `P2-REPORT` | 1.5 h | Final evidence consolidation | Normalize action logs, findings, attack paths, intelligence, coordinated activity, and limitations | Approved platform | Cadre may clarify reporting requirements, not rewrite student work |
| `P2-D07-B04` | `P2-OPS` | 1.5 h | Targeted final validation / cleanup preparation | Close critical evidence gaps and prepare directed final state | Phase 2 range | No unnecessary disruptive activity late in exercise |
| `P2-D07-B98` | `P2-REPORT` | 0.75 h | Daily report and final-day plan | Report current end state and priorities for closeout | Approved platform |  |
| `P2-D07-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm final report and briefing assignments | Range / classroom |  |

### Day 18 — Phase 2 Final Report, Briefing, and Closeout

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D08-B01` | `P2-DAILY-RECAP` | 0.25 h | Final operating recap | Confirm final state, evidence, unresolved issues, and stop time | Range |  |
| `P2-D08-B02` | `P2-OPS` | 1.5 h | Directed final validation and handback actions | Complete only approved remaining checks, terminate sessions, preserve evidence, and restore as directed | Phase 2 range | Range master controls handback |
| `P2-D08-B03` | `P2-CLOSE` | 2.0 h | Final report completion | Produce concise approach, findings, attack path, coordination, intelligence contribution, limitations, and final compromise | Approved platform | Verify report receipt |
| `P2-D08-B04` | `P2-CLOSE` | 2.0 h | Syndicate final briefings | Present findings, decisions, evidence, coordination, adaptation, and final state | Classroom | Cadre and supporting elements attend as approved |
| `P2-D08-B05` | `P2-CLOSE` | 1.0 h | Scenario debrief and technical AAR | Compare approaches, outcomes, failures, safeguards, and lessons without ranking syndicates | Classroom | Capture defects and improvement items |
| `P2-D08-B06` | `P2-CLOSE` | 0.5 h | Course evidence and equipment closeout | Confirm submissions, remove/surrender controlled material, and complete handback actions | Classroom / range | Follow retention and sanitization policy |
| `P2-D08-B99` | `P2-CLOSE` | 0.25 h | Instructional close | Communicate next administrative actions and preserve completion-decision controls | Classroom | Graduation is separate administrative activity |

## Cohort Adaptation Rules

The chief instructor may change dates, block order, duration, or method after coordination with cadre and supporting elements when:

- prerequisites remain satisfied;
- mandatory content and protected milestones remain intact;
- safety, scope, evidence, and student-support capacity are preserved;
- M10 mandatory core remains covered;
- M12 remains a full individual day before Phase 2;
- M13 precedes M14 during a controlled Phase 2 pause; and
- material changes are recorded below.

Use [[01-program/schedule-variants|Schedule Variants]] for approved seven-, eight-, and nine-day Phase 2 patterns and contingency rules. Do not invent a compressed, remote, or other repeatable model without TCOD approval.

## Delivery Revision Log

Record material changes in the cohort operating POI. Routine break timing and minor pacing changes do not require an entry unless they affect objectives, milestones, labs, staffing, evidence, or safety.

| Date/time | Affected execution block / stable activity | Change | Reason / impact | Approved by | Communicated to |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Daily Delivery Record

The active cohort may append or link a daily record containing:

- actual start/end and major deviations;
- instructor and support assignments;
- lab/range state and version;
- attendance and material student-support issues;
- evidence/submission status;
- unresolved technical or policy issues;
- next-day readiness actions; and
- accepted workarounds or stop-work decisions.

Access-controlled student performance details must not be placed in the broadly shared POI.
