---
id: POI-001
title: CODEC Advanced Program of Instruction
type: program-of-instruction
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: generated
last_reviewed: 2026-08-24
tags: [poi, schedule, cohort-control, delivery]
course_version: "0.9.0"
poi_mode: reference
cohort_id: REFERENCE-BASELINE
start_date:
end_date:
chief_instructor: TBD-on-delivery-branch
hosting_organization: TBD-on-delivery-branch
timezone: TBD-on-delivery-branch
reference_delivery_days: 17
reference_phase_2_days: 9
reference_phase_2_operational_days: 8
reference_stand_down_days: 1
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# CODEC Advanced Program of Instruction

## Authority and Use

This file is the fully populated **reference POI** for the main branch. It defines the approved relative-day schedule, milestones, stable activities, prerequisites, nominal planning durations, and adaptation controls for CODEC Advanced version `1.0.0`.

For an active delivery, cadre create a delivery branch and convert this reference into the **cohort operating POI** by adding calendar dates, start times, instructors, locations, lab/range versions, scenario selection, accepted adaptations, and revision history. The cohort operating POI becomes authoritative for that delivery.

> [!danger] Do not operate from an unactivated reference POI
> Student delivery requires a populated cohort activation record, approved scenario and technical environments, validated labs and range, confirmed staffing, generated student package, and a documented go/no-go decision.

> [!warning] Scenario-detail boundary
> Days 8 and 10–16 contain only protected program anchors. Detailed scenario tasking, injects, operational cycles, reporting cadence, and technical milestones will be added after an approved Phase 2 scenario package is developed.

## Cohort Activation Record

Complete this table on the delivery branch.

| Field                                     | Cohort value                                                             |
| ----------------------------------------- | ------------------------------------------------------------------------ |
| Cohort identifier                         | `TBD`                                                                    |
| Course version                            | `1.0.0` reference; replace with approved delivery version                |
| Delivery branch                           | `TBD`                                                                    |
| Source commit                             | `TBD`                                                                    |
| Hosting organization                      | `TBD`                                                                    |
| Delivery location                         | `TBD`                                                                    |
| Time zone                                 | `TBD`                                                                    |
| Start date                                | `TBD`                                                                    |
| End date                                  | `TBD`                                                                    |
| Daily start baseline                      | `TBD`                                                                    |
| Chief instructor                          | `TBD`                                                                    |
| Range master                              | `TBD`                                                                    |
| Backend lead                              | `TBD`                                                                    |
| Assessment coordinator                    | `TBD`                                                                    |
| Scenario control lead                     | `TBD`                                                                    |
| Student count                             | `TBD`                                                                    |
| Syndicate structure                       | `TBD`                                                                    |
| Selected Phase 2 duration                 | 7, 8, or 9 days; 9-day reference                                         |
| Selected scenario                         | `TBD`; must be approved                                                  |
| Scenario version                          | `TBD`                                                                    |
| Range contract                            | `TBD`; record contract ID and version                                    |
| Range implementation release              | `TBD`; external cyber-range deployment identifier/version                |
| Range-contract validation record          | `TBD`; required before Phase 2 go/no-go                                  |
| Scenario student-package build identifier | `TBD`; required before scenario student material is issued               |
| Go/no-go record                           | `TBD`                                                                    |
| Student export build identifier           | `TBD`                                                                    |

## Reference Delivery Structure

| Segment | Reference placement | Net planned content | Control |
|---|---|---:|---|
| M00–M11 instruction and practice | Days 1–5 | 37.25 module hours | Protected daily module order; prerequisite-preserving adaptation only |
| Planned stand-down | Day 6 | No planned instruction | Controlled recovery activation only |
| M12 individual final practical | Day 7 | 8 hours maximum | Individual practical in LAB-04 |
| Scenario introduction | Day 7 after M12 | 0.75–1.0 h | Context and assignments only; detailed planning starts Day 8 |
| Phase 2 delivery window | Days 8–16 | 9 days | Eight operational days plus the Day 9 M13/M14 pause |
| Course closeout | Day 17 | Administrative and course-level closeout | Phase 2 AAR already complete by end of Day 16 |
| **Reference calendar** | **17 numbered days** | Approximately three intensive weeks | Cohort calendar controlled on delivery branch |

Reference block durations are relative and do not assign fixed clock times. The active cohort POI inserts breaks and actual start/end times. Normal elapsed days should remain within a ten-hour planning ceiling and normally contain approximately eight to nine hours of net instructional or operational activity.

## Activity Identifier Model

- **Stable activity IDs** describe the controlled program activity and remain unchanged when the calendar moves, for example `P1-M04-LAB` or `P2-M13-01`.
- **Execution block IDs** describe placement in this reference schedule, for example `P1-D03-B03`.
- The delivery branch may change execution block IDs while retaining the stable activity ID and recording material changes in the revision log.
- Repeating activities such as `P2-OPS` and `P2-REPORT` may appear in multiple execution blocks.

## Fixed Milestones

| Milestone | Reference point | Cohort date | Readiness authority | Status / notes |
|---|---|---|---|---|
| M00 operating baseline complete | End of Day 1 | Individual M00 workstation-readiness record, sampled lightweight evidence entry, and consolidated instructor readiness decision | Chief instructor | Required before continued technical activity; remediation or infrastructure recovery recorded |
| M00–M11 core complete | End of Day 5 | `TBD` | Chief instructor and module leads | Required before M12 |
| Stand-down / recovery decision | Before Day 6 | `TBD` | Chief instructor | Day 6 remains off unless controlled activation is approved |
| M12 go/no-go | Before Day 7 | `TBD` | Chief instructor and range master | LAB-04 must be reset and validated |
| M12 complete | Day 7 before scenario introduction | `TBD` | Chief instructor | Required attendance and evidence submission |
| Scenario introduction release | Day 7 after M12 | `TBD` | Chief instructor and scenario control | Scenario package and syndicate assignments ready |
| Phase 2 operations go/no-go | Before Day 8 | `TBD` | Chief instructor, range master, scenario control | Range, staffing, syndicates, communications, and reporting validated |
| M13/M14 pause readiness | Before Day 9 | `TBD` | Chief instructor, scenario control, module leads | LAB-05 must be available, isolated, reset, and validated for M13 and M14 |
| Phase 2 close and AAR | End of Day 16 | `TBD` | Chief instructor and scenario control | Final scenario outputs, handback, and Phase 2 AAR complete |
| Course closeout and graduation | Day 17 | `TBD` | Hosting organization and chief instructor | Course AAR, cleanup, feedback, and administrative closeout |

# Reference Schedule

## Phase 1 — M00 to M11

### Day 01 — M00 Course Introduction and Technical Baseline

**Daily intent:** Establish the authorized operating model, refresh the Linux and networking baseline, introduce the Cyber Kill Chain as course methodology, validate the student workstation/lab workflow, and establish note-taking, evidence, and reporting discipline.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D01-B01` | `P1-M00-01` | 0.5 h | Course opening and administrative orientation | Confirm course purpose, student identifiers, support routes, attendance, and delivery expectations | Classroom systems | First day replaces prior-day recap |
| `P1-D01-B02` | `P1-M00-01` | 0.75 h | Authorization, scope, lab rules, safety, and stop-work | Establish operating boundaries before technical activity | Classroom | Use cohort-specific ROE and policy additions |
| `P1-D01-B03` | `P1-M00-01` | 3.0 h | Linux revisit | Refresh navigation, files, permissions, processes, services, package/tool handling, pipes, redirection, and troubleshooting | Student workstation | Majority of Day 1 remains technical-baseline refresh |
| `P1-D01-B04` | `P1-M00-01` | 2.0 h | Networking revisit | Refresh addressing, subnets, routes, ports, protocols, name resolution, client/server behavior, and traffic-flow reasoning | Classroom / student workstation | Use controlled examples and immediate checks |
| `P1-D01-B05` | `P1-M00-01` | 0.5 h | Cyber Kill Chain and course methodology | Frame how reconnaissance, access, exploitation, actions, evidence, and reporting connect across the course | Classroom | Methodology only; module-specific techniques follow later |
| `P1-D01-B06` | `P1-M00-01` | 1.0 h | Note taking, screenshots, evidence, and reporting workflow | Establish Kali/XFCE regional screenshots, Obsidian, evidence naming, source/target records, and submission expectations | Student workstation / classroom platform | Validate the cohort submission route |
| `P1-D01-B07` | `P1-M00-01` | 0.25 h | Lab setup and access validation | Confirm approved tools, student package, credentials, network access, and support path | Student workstation | Resolve blockers before Day 2 |
| `P1-D01-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Review operating baseline, unresolved access issues, evidence location, and Day 2 preparation | Classroom | Minimum 10 minutes; 15 minutes planned |

**Net scheduled activity:** 8.25 hours before flexible breaks; M00 itself contains 8 net instructional hours.

### Day 02 — M01 Information Gathering, M02 File Transfers, M03 Scanning and Enumeration

**Daily intent:** Move from validated information collection through safe file-transfer capability into network discovery, scanning, service enumeration, vulnerability research, and evidence-based prioritization.

| Execution block | Stable activity  | Nominal duration | Module / activity                              | Method and outcome                                                                                                                              | Environment                   | Lead preparation / flex notes                                      |
| --------------- | ---------------- | ---------------: | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ------------------------------------------------------------------ |
| `P1-D02-B01`    | `P1-DAILY-RECAP` |           0.25 h | Prior-day recap                                | Reconstruct authorization, evidence, Linux/networking, and course methodology                                                                   | Classroom                     | Resolve blockers before technical progression                      |
| `P1-D02-B02`    | `P1-M01-01`      |            1.5 h | M01 — Information Gathering                    | Passive-recon principles, target identification, email and credential-source awareness, search methods, OSINT, validation, and concise notes    | Classroom / approved research | Detailed technique depth belongs in M01                            |
| `P1-D02-B03`    | `P1-TRANSITION`  |           0.25 h | M01 check and transition                       | Validate information record and establish transfer requirements                                                                                 | Classroom                     | Preserve M01 → M02 order                                           |
| `P1-D02-B04`    | `P1-M02-01`      |           0.75 h | M02 transfer methods and decision model        | Compare Windows, Linux, protected, miscellaneous, and living-off-the-land transfer approaches                                                   | Classroom / LAB-01            | Safety and detection-evasion boundaries resolved in M02 workstream |
| `P1-D02-B05`    | `P1-M02-LAB`     |           1.75 h | M02 demonstration and practice                 | Transfer, verify integrity, troubleshoot, and remove temporary services                                                                         | LAB-01                        | LAB-01 validated; fallback prepared                                |
| `P1-D02-B06`    | `P1-TRANSITION`  |           0.25 h | M02 check and LAB transition                   | Confirm evidence and final state; establish LAB-02 scope                                                                                        | LAB-01 / classroom            |                                                                    |
| `P1-D02-B07`    | `P1-M03-01`      |           1.25 h | M03 discovery, scanning, and enumeration model | Explain scope conversion, host discovery, scanning, service identification, enumeration methodology, vulnerability research, and prioritization | Classroom / LAB-02            | Exact topic placement resolved in M03 workstream                   |
| `P1-D02-B08`    | `P1-M03-LAB`     |           2.25 h | M03 demonstration and practice                 | Build and interpret an accurate host/service inventory and research candidate vulnerabilities                                                   | LAB-02                        | Preserve findings for M04                                          |
| `P1-D02-B98`    | `P1-INT-01`      |            0.5 h | Day 2 integration and immediate checks         | Connect information, transfer, scanning, enumeration, evidence, and next-action decisions                                                       | Classroom / labs              | Record material assistance and blockers                            |
| `P1-D02-B99`    | `P1-DAILY-CLOSE` |           0.25 h | Daily closeout                                 | Confirm evidence, lab final state, and M04 prerequisites                                                                                        | Classroom / LAB-02            |                                                                    |

**Net scheduled activity:** 9.0 hours before flexible breaks.

### Day 03 — M04 Exploitation Basics, M05 AD Overview, M06 AD Initial Attack Vectors

**Daily intent:** Convert validated enumeration into controlled exploitation, establish a concise Active Directory mental model, and begin authorized AD initial-access workflows.

| Execution block | Stable activity  | Nominal duration | Module / activity                          | Method and outcome                                                                                                                         | Environment        | Lead preparation / flex notes             |
| --------------- | ---------------- | ---------------: | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------ | ----------------------------------------- |
| `P1-D03-B01`    | `P1-DAILY-RECAP` |           0.25 h | Prior-day recap                            | Reconstruct information-to-enumeration decisions and candidate vulnerability evidence                                                      | Classroom          |                                           |
| `P1-D03-B02`    | `P1-M04-01`      |            0.5 h | M04 exploitation model                     | Introduce shells, payload staging, exploit selection, manual/framework-assisted methods, credential attacks, stop conditions, and evidence | Classroom / LAB-02 | Exact technique set belongs in M04        |
| `P1-D03-B03`    | `P1-M04-LAB`     |            2.5 h | M04 demonstration and practice             | Execute approved exploitation workflows, validate access/impact, troubleshoot, and preserve evidence                                       | LAB-02             | Primary and fallback demonstrations ready |
| `P1-D03-B04`    | `P1-TRANSITION`  |           0.25 h | LAB-02 close and AD transition             | Confirm final state and connect exploitation principles to domain environments                                                             | LAB-02 / classroom |                                           |
| `P1-D03-B05`    | `P1-M05-01`      |           0.75 h | M05 — Active Directory Overview            | Establish physical/logical components, identity, authentication, authorization, and remote-management/access concepts                      | Classroom          | Concise foundation only; no dedicated lab |
| `P1-D03-B06`    | `P1-TRANSITION`  |           0.25 h | AD foundation check                        | Confirm terminology and prerequisites for M06                                                                                              | Classroom          |                                           |
| `P1-D03-B07`    | `P1-M06-01`      |            1.0 h | M06 initial-access conditions and strategy | Explain poisoning, relay, shell access, IPv6, passback, remote-access paths, credential handling, and initial internal strategy            | Classroom / LAB-03 | Exact technique set belongs in M06        |
| `P1-D03-B08`    | `P1-M06-LAB`     |            2.5 h | M06 demonstration and practice             | Execute authorized initial-access methods and validate identity, privilege, evidence, and limitations                                      | LAB-03             | Reset checkpoints and fallback ready      |
| `P1-D03-B98`    | `P1-INT-01`      |           0.25 h | Day 3 immediate checks                     | Connect M04 exploitation decisions to AD initial access                                                                                    | Classroom / LAB-03 |                                           |
| `P1-D03-B99`    | `P1-DAILY-CLOSE` |           0.25 h | Daily closeout                             | Confirm LAB-03 state and foothold assumptions for M07                                                                                      | LAB-03             |                                           |

**Net scheduled activity:** 8.5 hours before flexible breaks.

### Day 04 — M07 AD Post-Compromise Enumeration and M08 AD Post-Compromise Attacks

**Daily intent:** Enumerate domain and host relationships after compromise, convert evidence into attack paths, and execute controlled post-compromise techniques.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D04-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct initial-access conditions, identity, privilege, and evidence | Classroom |  |
| `P1-D04-B02` | `P1-M07-01` | 1.0 h | M07 enumeration model | Explain domain objects, permissions, sessions, services, shares, credentials, SMB context, and attack-path questions | Classroom / LAB-03 | Tool classification resolved in M07 workstream |
| `P1-D04-B03` | `P1-M07-LAB` | 2.0 h | M07 demonstration and practice | Collect, correlate, and prioritize AD and host data using approved methods | LAB-03 | Validate tool compatibility and output |
| `P1-D04-B04` | `P1-TRANSITION` | 0.25 h | M07 attack-path check | Confirm facts, hypotheses, priorities, and prerequisites for M08 | Classroom / LAB-03 |  |
| `P1-D04-B05` | `P1-M08-01` | 1.25 h | M08 post-compromise attack model | Explain pass attacks, credential dumping/cracking, Kerberoasting, impersonation, LNK/GPP paths, Mimikatz context, and strategy | Classroom / LAB-03 | Exact scope belongs in M08 |
| `P1-D04-B06` | `P1-M08-LAB` | 3.25 h | M08 demonstration and practice | Select and execute approved attacks, validate privilege/impact, troubleshoot, and record evidence | LAB-03 | Reset and credential-handling controls ready |
| `P1-D04-B98` | `P1-INT-01` | 0.5 h | Controlled completion / spillover decision | Complete evidence, safe reset, and immediate-feedback checks; authorize up to 30 minutes of Day 5 spillover if required | LAB-03 / classroom | Record spillover in cohort POI |
| `P1-D04-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm attack-path state and Day 5 priorities | LAB-03 |  |

**Net scheduled activity:** 8.75 hours before flexible breaks. Up to 0.5 hour may transfer to the opening of Day 5 through the controlled spillover rule.

### Day 05 — M09 AD Domain Compromise, M10 Additional AD Attacks, M11 Pivoting and Persistence

**Daily intent:** Complete the Phase 1 AD progression through domain compromise, protected additional-attack content, controlled pivoting, persistence awareness, cleanup, restoration, and LAB-03 final-state control.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D05-B01` | `P1-DAILY-RECAP` | 0.25 h | Prior-day recap | Reconstruct the current attack path, privilege, evidence, and limitations | Classroom |  |
| `P1-D05-B02` | `P1-M08-LAB` | 0–0.5 h | Controlled Day 4 spillover | Complete only approved M08 evidence, checks, or safe reset | LAB-03 | Skip when Day 4 completed normally |
| `P1-D05-B03` | `P1-M09-01` | 1.0 h | M09 domain-compromise strategy | Explain conditions, NTDS.dit handling, golden-ticket context, validation, and restoration | Classroom / LAB-03 | Exact techniques belong in M09 |
| `P1-D05-B04` | `P1-M09-LAB` | 2.0 h | M09 demonstration and practice | Execute approved domain-compromise workflows and validate highest authorized impact | LAB-03 | Credential-material controls enforced |
| `P1-D05-B05` | `P1-M10-01` | 0.75 h | M10 required core | Explain AD CS ESC1 identity-trust failure, patch-state reasoning, validation boundaries, impact, and distinction from credential/configuration/ticket abuse | Classroom / LAB-03 | Current vulnerability examples require delivery-time validation |
| `P1-D05-B06` | `P1-M10-LAB` | 1.25 h | M10 controlled ESC1 validation and checks | Demonstrate or practice the approved ESC1 identity-issuance proof; optional comparison or triage enrichment only when time allows | LAB-03 | Reduce optional comparison and patch-state triage first under pressure |
| `P1-D05-B07` | `P1-M11-01` | 0.75 h | M11 pivoting and persistence model | Explain access versus reachability, authorized pivot boundaries, method selection, evidence preservation, persistence awareness, cleanup, restoration, and final-state control | Classroom / LAB-03 | Ligolo-ng is the required practical path; persistence remains instructor-directed |
| `P1-D05-B08` | `P1-M11-LAB` | 1.25 h | M11 Ligolo-ng practical and quick demonstrations | Students follow the approved Ligolo-ng single-hop pivot; instructor demonstrates proxychains, portproxy, and persistence-awareness only as time permits; capture evidence and final state | LAB-03 | No broad scanning, AD CS reuse, credential dumping, or unrestricted persistence |
| `P1-D05-B98` | `P1-INT-01` | 0.5 h | Phase 1 immediate checks and M12 readiness review | Confirm required core coverage, evidence gaps, remediation needs, and LAB-04 prerequisites | Classroom / LAB-03 | Chief instructor records readiness issues |
| `P1-D05-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm Day 6 status and Day 7 M12 preparation | Classroom |  |

**Net scheduled activity:** 8.0 hours before flexible breaks, or 8.5 hours when the full spillover block is used.

### Day 06 — Planned Stand-Down

**Daily intent:** Provide planned rest and recovery. Day 6 is not scheduled instructional time.

| Execution block | Stable activity | Nominal duration | Activity | Control |
|---|---|---:|---|---|
| `P1-D06-OFF` | `P1-STAND-DOWN` | Full day | Planned stand-down | No attendance or course activity unless the chief instructor authorizes controlled recovery activation |

Day 6 may be activated only for material recovery, safety-driven rescheduling, prerequisite completion, or restoration of a required lab state. Activation is recorded in the cohort POI and may not introduce new scope.

## Day 07 — M12 Final Practical and Phase 2 Scenario Introduction

**Daily intent:** Assess individual end-to-end AD capability, then provide the minimum scenario context and syndicate assignments needed for Day 8.

| Execution block | Stable activity | Nominal duration | Module / activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P1-D07-B01` | `P1-M12-FP` | 8.0 h maximum | M12 — Final Practical: Phase 1 | Individual Active Directory full mission profile: plan, discovery, access, enumeration, attack-path execution, adaptation, evidence, highest authorized compromise, cleanup, and final state | LAB-04 | Allocation includes briefing, directed practical check-ins, report preparation, breaks, and debrief; no solution disclosure |
| `P1-D07-B02` | `P2-START` | 0.75–1.0 h | Phase 2 scenario introduction | Provide scenario context, syndicate assignments, initial roles, high-level rules, next-day reporting time, and immediate preparation tasks | Classroom | Detailed planning and task organization begin Day 8 |
| `P1-D07-B99` | `P1-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm M12 evidence receipt, syndicate assignments, and Day 8 reporting time | Classroom |  |

## Phase 2 Delivery Window — Days 08 to 16

### Day 08 — Phase 2 Start

**Protected intent:** Complete the detailed scenario brief, syndicate planning, operating setup, and initial scenario activity.

| Execution block | Stable activity | Nominal duration | Activity | Control |
|---|---|---:|---|---|
| `P2-D08-B01` | `P2-START` | Scenario-controlled | Detailed brief, planning, roles, communications, evidence, and operating setup | Exact content and duration owned by the approved scenario package |
| `P2-D08-B02` | `P2-OPS` | Scenario-controlled | Initial authorized scenario activity | Must establish the context required for the Day 9 web pause |
| `P2-D08-B98` | `P2-REPORT` | Scenario-controlled | Directed reporting and coordination | Format and cadence owned by scenario package |
| `P2-D08-B99` | `P2-DAILY-CLOSE` | Minimum 0.17 h | Daily closeout | Confirm handover, evidence, and Day 9 pause readiness |

### Day 09 — Formal Web Instructional Pause

**Daily intent:** Suspend student access to the Phase 2 scenario, preserve the end-of-Day-8 scenario state, and deliver M13 and M14 with practical activity in LAB-05. Scenario operations do not resume until Day 10.

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment | Lead preparation / flex notes |
|---|---|---:|---|---|---|---|
| `P2-D09-B01` | `P2-DAILY-RECAP` | 0.25 h | Preserved-state recap | Review the recorded end-of-Day-8 context, evidence, handover, and web-capability requirement without reconnecting to the scenario range | Classroom | No scenario-range access and no new scenario tasking |
| `P2-D09-B02` | `P2-WEB-PAUSE` | 0.25 h | Formal pause-state confirmation | Confirm student scenario access is suspended and the end-of-Day-8 state is preserved for Day 10 | Classroom / cadre control | Scenario control and range master record the preservation state |
| `P2-D09-B03` | `P2-M13-01` | 4.0 h | M13 — Web Application Enumeration | Explanation, demonstration, guided/referenced practice, handoff packet, evidence, and debrief | LAB-05 — Docker-hosted FailSafe on Debian 12 | Enumerate HTTP surface, technology, Burp flows, endpoint/input map, and M14 handoff packet |
| `P2-D09-B04` | `P2-M14-01` | 4.0 h | M14 — Find & Exploit Common Web Vulnerabilities | Explanation, demonstration, guided/referenced testing, safe impact validation, evidence, and debrief | LAB-05 — Docker-hosted FailSafe on Debian 12 | Validate SQLi, XSS local capture, optional authentication checks, IDOR, examples, and stop conditions |
| `P2-D09-B05` | `P2-WEB-HANDOFF` | 0.25 h | Day 10 handoff preparation | Relate M13/M14 learning to the preserved scenario context and record Day 10 planning considerations without reopening scenario access | Classroom | Scenario remains paused through Day 9 |
| `P2-D09-B99` | `P2-DAILY-CLOSE` | 0.25 h | Daily closeout | Confirm M13/M14 evidence, preserved scenario state, and Day 10 reporting requirements | Classroom | Scenario access remains suspended |

**Net scheduled activity:** 9.0 hours before flexible breaks.

### Days 10–15 — Scenario-Controlled Operations

Day 10 begins by restoring authorized student access and resuming from the preserved end-of-Day-8 scenario state. No Day 9 scenario progression is assumed. The following anchors apply each day. Detailed execution blocks are intentionally deferred to the approved scenario package.

| Stable activity | Required purpose |
|---|---|
| `P2-DAILY-RECAP` | Reconstruct current state, handover, evidence, priorities, and safety conditions |
| `P2-OPS` | Conduct authorized scenario activity and apply M00–M14 capability as applicable |
| `P2-REPORT` | Submit directed reporting, requests, limitations, and next actions |
| `P2-DAILY-CLOSE` | Confirm handover, evidence, cleanup, rest, and next-day requirements |

### Day 16 — Phase 2 Completion and AAR

**Protected intent:** Complete final scenario activity, reporting, briefing, handback, and the Phase 2 AAR by the end of the day.

| Execution block | Stable activity | Nominal duration | Activity | Control |
|---|---|---:|---|---|
| `P2-D16-B01` | `P2-OPS` | Scenario-controlled | Final authorized scenario activity and evidence closure | Exact tasking owned by scenario package |
| `P2-D16-B02` | `P2-CLOSE` | Scenario-controlled | Final report, briefing, environment handback, and close | Required outputs owned by scenario and assessment packages |
| `P2-D16-B03` | `P2-CLOSE` | Minimum 1.0 h | Phase 2 technical AAR | Complete before Day 17; capture lessons, defects, safeguards, and improvement items |

## Day 17 — Course Closeout, Cleanup, and Graduation

**Daily intent:** Close the course after Phase 2 is complete. Day 17 does not contain the Phase 2 AAR.

| Execution block | Stable activity | Nominal duration | Activity | Method and outcome | Environment |
|---|---|---:|---|---|---|
| `C-D17-B01` | `COURSE-AAR` | 1.5 h | Course AAR | Review course-level learning, delivery, support, safety, and improvement themes | Classroom |
| `C-D17-B02` | `COURSE-EVIDENCE-CLOSE` | 1.0 h | Evidence submission and administrative completion | Confirm required submissions, outstanding records, and completion-control inputs | Classroom platform |
| `C-D17-B03` | `COURSE-CLEANUP` | 1.5 h | Account and workstation cleanup | Remove temporary data, terminate access, sanitize as directed, and confirm final state | Student workstation / course systems |
| `C-D17-B04` | `COURSE-HANDBACK` | 1.0 h | Equipment and controlled-material return | Complete inventory, handback, and discrepancy reporting | Classroom / stores |
| `C-D17-B05` | `COURSE-FEEDBACK` | 0.5 h | Student feedback | Collect structured feedback without affecting completion decisions | Classroom / approved form |
| `C-D17-B06` | `COURSE-GRADUATION` | 1.0 h | Graduation and administrative close | Conduct recognition and communicate post-course actions | Hosting organization |

## Cohort Adaptation Rules

The chief instructor may change dates, block order, duration, or method after coordination with cadre and supporting elements when:

- prerequisites remain satisfied;
- mandatory content and protected milestones remain intact;
- safety, scope, evidence, and student-support capacity are preserved;
- M10 mandatory core remains covered;
- Day 6 is activated only through the controlled recovery rule;
- M12 remains an eight-hour-maximum individual practical before Phase 2 operations;
- M13 precedes M14 during the formal Phase 2 pause;
- Phase 2 close and AAR remain complete by the end of the selected final scenario day; and
- material changes are recorded below.

Use [[01-program/schedule-variants|Schedule Variants]] for approved non-scenario controls and provisional Phase 2 variation boundaries. Do not invent a compressed, remote, or other repeatable model without TCOD approval.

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
