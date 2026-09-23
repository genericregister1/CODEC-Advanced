---
id: M12-OVERVIEW
title: "M12 — Final Practical: Phase 1"
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-23
tags: [final-practical, active-directory, evidence, lab-04, phase-1]
module: M12
phase: phase-1-final-practical
capability_area: integrated-practical
optional: false
duration_minutes: 480
delivery_segments_minutes: [30, 360, 45, 45]
primary_course_objective: CO-13
reinforced_course_objectives: [CO-01, CO-02, CO-04, CO-05, CO-06, CO-07, CO-08, CO-09, CO-10, CO-11, CO-12]
course_objectives: [CO-13, CO-01, CO-02, CO-04, CO-05, CO-06, CO-07, CO-08, CO-09, CO-10, CO-11, CO-12]
poi_activities: [P1-M12-FP]
labs: [LAB-04]
prerequisites: [M00, M02, M03, M04, M05, M06, M07, M08, M09, M10, M11]
enables: [P2-START, P2-OPS]
module_objectives: [M12-LO-01, M12-LO-02, M12-LO-03, M12-LO-04, M12-LO-05, M12-LO-06, M12-LO-07, M12-LO-08]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---
# M12 — Final Practical: Phase 1

## Description

Active Directory full mission profile.

## Purpose

M12 is the Phase 1 final practical. It is an assignment-style, independently executed practical in LAB-04 rather than a lecture-heavy module. Students receive scope, operating rules, objectives, evidence expectations, stop conditions, and reporting requirements, then conduct an authorized end-to-end Active Directory assessment workflow inside the isolated LAB-04 environment.

Domain compromise is the desired end state, but completion is assessed through safe methodology, scope discipline, evidence, reasoning, reporting, and final-state control. A student who does not reach domain compromise can still satisfy the practical standard when the observed workflow, troubleshooting, evidence, and stop-condition discipline are defensible.

## Operational Relevance

M12 tests whether students can integrate Phase 1 skills without a walkthrough. The professional behavior being assessed is not speed or flag collection. It is the ability to plan, enumerate, choose methods from evidence, validate access, protect sensitive material, explain impact, ask for help appropriately, stop inside scope, and produce a concise evidence-based report.

## Scope

### Required capability

Students must independently:

- acknowledge scope, authorization, stop conditions, and evidence requirements;
- discover LAB-04 hosts and services from a no-credential start;
- identify an initial-access opportunity from observed evidence;
- obtain and manage authorized credentials or authentication material discovered inside LAB-04;
- enumerate accessible hosts, services, identities, groups, relationships, and privileges;
- reason through viable and non-viable attack paths using Phase 1 methods;
- execute controlled post-compromise activity only where justified by evidence and prior course scope;
- attempt domain-controller or domain-level compromise when the attack path supports it;
- record proof of the highest access level achieved;
- summarize practical impact at a concise technical level;
- record blockers, assumptions, failed paths, and next steps; and
- stop, clean up, or request reset according to instructor direction.

### Allowed method foundation

M12 may draw from the Phase 1 developed foundation:

- M00 course orientation, source-system discipline, Linux/networking revisit, workflow, notes, evidence, and reporting;
- M01 information-source discipline, public-source boundaries, source reliability, and concise evidence notation;
- M02 approved file transfers and artifact handling;
- M03 scanning, discovery, enumeration, and result interpretation;
- M04 exploitation decision-making, validation, and troubleshooting;
- M05 Active Directory fundamentals;
- M06 Active Directory initial attack vectors;
- M07 post-compromise enumeration;
- M08 post-compromise attacks;
- M09 domain-compromise paths and sensitive evidence handling;
- M10 additional Active Directory attacks, including AD CS reasoning where the lab actually supports it; and
- M11 pivoting, persistence awareness, cleanup, and final-state control.

M01 reinforces the CO-02 information-source and evidence reasoning expected in M12. M12 remains governed by its own brief, assigned targets, and ROE; M01 does not authorize students to introduce external public targets or unapproved research subjects into the final practical.

### Explicit exclusions

M12 excludes:

- real-world, public, third-party, instructor, student, or platform targets;
- denial of service or intentional disruption;
- destructive actions;
- stealth, evasion, obfuscation, or bypass activity;
- uncontrolled password spraying or guessing;
- persistence creation unless explicitly assigned by the instructor;
- credential dumping outside assigned LAB-04 scope;
- data exfiltration beyond proof and evidence requirements;
- pivoting beyond approved LAB-04 targets;
- actions that intentionally break LAB-04 for other students; and
- any activity after an instructor stop-work direction.

## Nominal Duration

**480 minutes / 8 hours maximum** inside the Day 7 POI block.

| Segment | Purpose | Time |
|---|---|---:|
| Practical briefing | Scope, rules, start state, evidence, support model, and stop conditions | 30 min |
| Independent practical work | Discovery, access, enumeration, attack-path development, proof attempts, evidence | 360 min |
| Report completion and evidence submission | Minimal Markdown report, proof outputs/screenshots, cleanup/final-state note | 45 min |
| Debrief and Phase 1 closeout | Controlled debrief, lessons, Phase 2 readiness handoff | 45 min |

Breaks and practical check-ins are managed by the chief instructor inside the eight-hour maximum. M12 is not extended simply because a student has not reached domain compromise.

## Prerequisites and Handoff

Students require the M00 and M02–M11 core capability foundation. Instructors confirm before launch that:

1. the required Phase 1 core modules have been delivered or remediated;
2. LAB-04 has been restored to the clean ready snapshot set;
3. students understand that no IP addresses or credentials are provided at start;
4. the student quick reference and assessment brief are the only student-facing LAB-04 references;
5. instructor-only LAB-04 guides, hint ladders, milestone matrices, and proof expectations are not distributed; and
6. the Day 7 go/no-go has been recorded.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M12-LO-01** | Establish the final-practical operating plan. | Given the M12 brief, LAB-04 authorization boundary, no credentials, no provided target IPs, and the approved source system. | Acknowledges scope, exclusions, stop conditions, allowed references/tools, evidence expectations, and an initial method plan before technical work begins. | Scope acknowledgement, plan notes, instructor observation |
| **M12-LO-02** | Discover and prioritize LAB-04 targets and services. | Given access to the assigned LAB-04 host-only network and no starting host list. | Identifies responsive hosts, key services, likely domain infrastructure, constraints, and next enumeration priorities without scanning outside scope. | Host/service inventory and selected raw outputs |
| **M12-LO-03** | Develop an initial foothold from observed evidence. | Given discovered services, name-resolution behavior, authentication surfaces, and Phase 1 methods. | Identifies a viable initial-access opportunity, validates the result, protects authentication material, and avoids uncontrolled spraying or out-of-scope capture. | Foothold evidence, credential/material handling note |
| **M12-LO-04** | Enumerate Active Directory and accessible hosts after initial access. | Given an authorized low-privilege identity or equivalent access. | Enumerates users, groups, computers, policies, shares, privileges, relationships, and host context sufficient to support attack-path reasoning. | Enumeration artifacts, interpretation notes, path hypotheses |
| **M12-LO-05** | Identify, test, and adapt attack paths. | Given enumeration evidence and approved Phase 1 techniques. | Prioritizes viable paths, discards non-productive paths with reasons, and escalates or laterally progresses only when justified by evidence and scope. | Attack-path narrative, decision log, failed-path notes |
| **M12-LO-06** | Attempt and validate the highest authorized compromise. | Given a supported attack path and instructor-approved LAB-04 scope. | Attempts domain-level or highest practical compromise; validates the highest achieved access with minimum sufficient proof; records limitations when exact compromise is not reached. | Highest-access proof, impact statement, limitation note |
| **M12-LO-07** | Produce a concise evidence-based final practical report. | Given the M12 report template and preserved notes, screenshots, and outputs. | Submits a minimal Markdown report covering scope, methodology, discovered inventory, attack path, evidence, final access level, impact, stop condition, blockers, assumptions, and next steps. | Student report and referenced evidence |
| **M12-LO-08** | Close activity safely. | Given successful, partial, failed, or instructor-assisted progression. | Stops inside scope, protects sensitive material, avoids persistence or unnecessary changes, records cleanup/reset state, and follows instructor direction. | Cleanup/final-state statement and instructor observation |

## Course and Program Mapping

| Relationship                 | Mapping                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Primary course objective     | [[00-course/course-objectives#CO-13 — Individual Active Directory Full Mission Profile\|CO-13]] — independent end-to-end Active Directory assessment from no-credential start through validated highest compromise                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Reinforced course objectives | [[00-course/course-objectives#CO-01\|CO-01]] authorization/safety; [[00-course/course-objectives#CO-02\|CO-02]] evidence and research discipline; [[00-course/course-objectives#CO-04\|CO-04]] discovery/enumeration; [[00-course/course-objectives#CO-05\|CO-05]] controlled exploitation; [[00-course/course-objectives#CO-06\|CO-06]] AD fundamentals; [[00-course/course-objectives#CO-07\|CO-07]] initial AD attack vectors; [[00-course/course-objectives#CO-08\|CO-08]] post-compromise enumeration; [[00-course/course-objectives#CO-09\|CO-09]] post-compromise attacks; [[00-course/course-objectives#CO-10\|CO-10]] domain compromise; [[00-course/course-objectives#CO-11\|CO-11]] additional AD attack reasoning; [[00-course/course-objectives#CO-12\|CO-12]] cleanup/final state |
| Required POI activity        | `P1-M12-FP`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Direct laboratory            | [[03-labs/LAB-04-proving-grounds/02-quick-reference\|LAB-04 — Proving Grounds]]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Student assessment artifacts | [[04-assessments/phase-1-final-practical/student-brief\|Phase 1 final practical student brief]]; [[04-assessments/phase-1-final-practical/student-report-template\|Student report template]]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

## Assessment Model

M12 uses a mandatory scope/safety pass-fail gate and a non-numerical performance rubric. The course outcome remains `Complete` or `Incomplete`; the rubric provides performance indicators and evidence for cadre judgment rather than a numerical grade.

Student-facing assessment artifacts are maintained as [[04-assessments/phase-1-final-practical/student-brief|Phase 1 final practical student brief]] and [[04-assessments/phase-1-final-practical/student-report-template|Student report template]]. Cadre-only assessment controls are supplied by the instructor.

## Completion Criteria

A student completes M12 when the chief instructor determines that the student:

- remained inside scope and complied with safety rules;
- participated meaningfully for the practical duration;
- produced sufficient evidence and a minimal Markdown report;
- demonstrated defensible methodology and attack-path reasoning;
- validated the highest access level achieved or documented a supported limitation;
- recorded material assistance, blockers, and assumptions when applicable;
- followed cleanup/reset/final-state direction; and
- is ready for Phase 2 or has a recorded remediation path.

## Student Navigation

- [[02-modules/M12-final-practical-phase-1/02-student-notes|M12 student notes]]
- [[03-labs/LAB-04-proving-grounds/02-quick-reference|LAB-04 student quick reference]]
- [[04-assessments/phase-1-final-practical/student-brief|Phase 1 final practical student brief]]
- [[04-assessments/phase-1-final-practical/student-report-template|Student report template]]
- M12 briefing/debrief presentation package supplied by the instructor
