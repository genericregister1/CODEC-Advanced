---
id: M00-OVERVIEW
title: M00 — Course Introduction
type: module-overview
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-03
tags: [course-orientation, authorization, linux, networking, readiness, evidence, cyber-kill-chain]
module: M00
phase: phase-1
capability_area: foundations
optional: false
duration_minutes: 480
concept_minutes: 245
demonstration_practice_minutes: 235
delivery_segments_minutes: [30, 45, 180, 120, 30, 60, 15]
primary_course_objective: CO-01
reinforced_course_objectives: []
course_objectives: [CO-01]
poi_activities: [P1-M00-01]
labs: []
prerequisites: []
enables: [M01, M02, M03, M04, M12, P2-OPS]
module_objectives: [M00-LO-01, M00-LO-02, M00-LO-03, M00-LO-04, M00-LO-05, M00-LO-06, M00-LO-07, M00-LO-08]
---

# M00 — Course Introduction

## Purpose

M00 establishes the operating, technical, and documentation baseline required for the rest of CODEC Advanced. Students learn how the course is organized, how authorization and scope govern every activity, how the bare-metal Kali workstation and isolated laboratories are used, how to revisit the Linux and networking skills required by later modules, how to maintain structured notes and minimum sufficient evidence, and how the Cyber Kill Chain provides a high-level mental model for later course activity.

M00 is a full technical-baseline day. It is not a short administrative orientation and does not assume that all students have the same Linux or networking experience.

## Operational Relevance

Technical capability is useful only when it is applied deliberately, inside authorization, with sufficient evidence and an understood final state. M00 establishes a repeatable operating model for the course:

```text
Know the environment → Confirm authorization → Inspect state
→ Act deliberately → Interpret the result → Preserve useful evidence
→ Restore the required final state
```

The same model supports individual Phase 1 practical activity, the M12 final practical, and collaborative Phase 2 operations.

## Scope

### Required capability

- Explain the course purpose, audience, Phase 1 and Phase 2 flow, module progression, expectations, assessment model, observation model, evidence model, and completion requirements.
- Identify the classroom, bare-metal Kali workstation, isolated local laboratories, approved Internet access, internal services, Phase 2 range relationship, and cohort support route at a high level.
- Apply authorization, scope, rules of engagement, stop-work, escalation, evidence-handling, cleanup, and final-state rules.
- Use the Linux shell to navigate, manage files, inspect ownership and permissions, manage a user-owned process, inspect services and logs, discover commands, use help, inspect packages, use variables, and build pipes and redirections.
- Interpret IPv4 addressing, CIDR, interfaces, MAC addresses, neighbor state, routes, gateways, TCP, UDP, ports, sockets, common protocols, DNS, and basic connectivity state.
- Distinguish host reachability from port, service, application, and authentication availability.
- Verify the assigned bare-metal Kali workstation, required applications, storage, browser, Burp Suite startup, Obsidian vault, VirtualBox inventory, VM adapters, snapshots, and one designated VM startup.
- Use Obsidian and core Markdown to maintain chronological, reproducible notes.
- Configure and use `xfce4-screenshooter` for regional captures and choose text or screenshots appropriately.
- Produce one lightweight readiness record and one lightweight evidence entry.
- Explain the seven Cyber Kill Chain phases, defensive interruption opportunities, and non-exclusive relationship to later CODEC Advanced modules.

### Explicit exclusions

- Broad host discovery, network scanning, service enumeration, fingerprinting, or prioritization; these belong to M03.
- Exploitation, authentication attacks, persistence, credential collection, lateral movement, or post-exploitation.
- Student packet-capture analysis; M00 includes only a short instructor demonstration.
- Kali virtual machines. The course source system is the assigned bare-metal Kali workstation.
- Student-created or modified VirtualBox networks.
- Student-created, deleted, or renamed snapshots.
- VPN changes, firewall reconfiguration, partitioning, formatting, bootloader changes, kernel/module changes, user creation, persistent shell-profile changes, or workstation reconfiguration without instructor approval.
- Student modification of service state; service control is demonstrated by the instructor only.
- General distribution upgrades, including `sudo apt full-upgrade`.
- Detailed Phase 2 scenario topology or scenario-controlled procedures.
- Detailed comparison of the Cyber Kill Chain and MITRE ATT&CK.

## Nominal Duration

**480 net instructional minutes** under `P1-M00-01`:

| Execution block | Content | Time |
|---|---|---:|
| `P1-D01-B01` | Course opening and administrative orientation | 30 min |
| `P1-D01-B02` | Authorization, scope, lab rules, safety, and stop-work | 45 min |
| `P1-D01-B03` | Linux revisit | 180 min |
| `P1-D01-B04` | Networking revisit | 120 min |
| `P1-D01-B05` | Cyber Kill Chain and course methodology | 30 min |
| `P1-D01-B06` | Notes, screenshots, evidence, and reporting workflow | 60 min |
| `P1-D01-B07` | Lab setup and access validation | 15 min |

The separate Day 1 daily closeout, `P1-D01-B99`, is controlled by the POI and is not counted in the M00 duration. Flexible breaks are directed by the instructor and are not included in the 480-minute total.

## Prerequisites and Starting Point

M00 has no prior CODEC Advanced module prerequisite. The course assumes basic Linux command-line and IPv4 networking familiarity, but delivery must accommodate mixed experience. Foundational concepts are briefly reintroduced before students practice the exact workflows required by later modules.

Students require:

- the assigned bare-metal Kali workstation;
- the cohort build manifest;
- a prebuilt student Obsidian vault;
- the completed cohort environment brief;
- approved classroom and Internet access;
- the delivered VirtualBox lab inventory; and
- instructor-provided values for controlled cohort placeholders.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M00-LO-01** | Explain the CODEC Advanced operating model. | Given the course overview, program structure, presentation, and instructor briefing. | Explains course purpose, Phase 1 and Phase 2, module progression, student and instructor responsibilities, formative observation, and principal completion requirements. | Instructor questioning and readiness acknowledgement |
| **M00-LO-02** | Apply authorization and operating rules. | Given the approved environment, cohort environment brief, rules of engagement, and controlled scenarios. | Identifies the approved source, target, path, and activity boundary; recognizes stop-work conditions; preserves context; notifies cadre; and explains evidence, cleanup, and final-state responsibilities. | Scenario responses and instructor observation |
| **M00-LO-03** | Operate the Linux filesystem and shell. | Given the assigned Kali workstation, approved disposable workspace, notes, and command references. | Safely navigates, creates, views, edits, copies, moves, removes, and organizes files and directories; uses help and command discovery; and explains relevant output. | Linux practical and saved output |
| **M00-LO-04** | Interpret Linux identity, permissions, processes, services, and tool state. | Given the assigned workstation, approved commands, a service demonstration, and controlled troubleshooting tasks. | Interprets identity, groups, symbolic and octal permissions, manages a user-owned process/job, interprets service/log state, locates commands, performs the approved package exercise, and uses `sudo` only as directed. | Practical observation and questions |
| **M00-LO-05** | Interpret and troubleshoot basic network state. | Given approved Internet and isolated-lab interfaces, controlled endpoints, and references. | Identifies interfaces, MAC and IPv4 addresses, prefixes, routes, neighbor state, sockets, and DNS behavior; distinguishes reachability layers; and applies the connectivity ladder without broad scanning. | Networking practical and controlled failure analysis |
| **M00-LO-06** | Verify workstation and laboratory readiness. | Given the cohort build manifest, Kali workstation, VirtualBox GUI, expected lab inventory, browser, Burp Suite, Obsidian, and one designated VM. | Confirms required versions, at least 20% free storage, required applications, exact VM inventory, adapters, snapshots, route separation, browser baseline, Burp startup, Obsidian access, and safe VM startup. | Workstation-readiness record |
| **M00-LO-07** | Maintain structured notes and minimum sufficient evidence. | Given the student vault, M00 templates, approved workspace, screenshot tool, and a controlled activity. | Creates structured notes, records exact commands and relevant output, distinguishes observation, hypothesis, interpretation, and result, records material failures and limitations, applies naming rules, and preserves raw output. | M00 note and evidence entry |
| **M00-LO-08** | Use the Cyber Kill Chain as a course methodology. | Given the approved Cyber Kill Chain notes, course mapping, and instructor-led discussion. | Recognizes and explains all seven phases using a reference, identifies defensive opportunities, relates selected modules to one or more phases, and explains why mapping is not one-to-one. | Instructor questioning and self-check |

## Course and Program Mapping

| Relationship                     | Mapping                                                                                                                                                               |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Primary course objective         | [[../../00-course/course-objectives#CO-01 — Authorization, Scope, Safety, and Evidence Discipline\|CO-01]]                                                            |
| Required POI activity            | `P1-M00-01`                                                                                                                                                           |
| Direct laboratory                | None; readiness is an embedded M00 practical                                                                                                                          |
| Authoritative environment detail | Completed cohort environment brief supplied for the active course run                                                                                                 |
| Course-wide evidence baseline    | [[../../04-assessments/evidence-requirements\|Evidence Requirements]] and [[../../04-assessments/reporting/lightweight-evidence-report\|Lightweight Evidence Report]] |

## Downstream Enablement

M00 directly enables:

- M01 browser, research, note, source-recording, and evidence readiness;
- M02 Linux file, path, permission, integrity, and cleanup readiness;
- M03 interface, addressing, routing, DNS, socket, and scope readiness;
- every later module’s authorization, evidence, and final-state discipline;
- M12 independent operating readiness; and
- Phase 2 team operating, evidence, and reporting discipline.

## Completion Evidence

M00 checks are formative readiness observations, not a numerical examination or independent module pass/fail gate.

Each student should complete:

1. an individually reviewed [[assets/exercise-files/m00-workstation-readiness-record|M00 Workstation Readiness Record]]; and
2. one lightweight practice entry using [[assets/exercise-files/m00-evidence-practice-record|M00 Evidence Practice Record]].

Cadre record topic-specific observations in the cadre-only M00 instructor checks. Safety, authorization, source/target/interface verification, and unresolved unsafe infrastructure states may trigger a temporary readiness hold.

## Release Dependencies

Before M00 can become `validated`:

- the cohort environment brief and build manifest must be instantiated;
- commands must be rehearsed on the delivered Kali 2026.2 cohort image;
- the exact VirtualBox version and VM inventory must be verified;
- the Print Screen shortcut procedure must be confirmed on the delivered desktop configuration;
- the approved evidence root, submission route, local test endpoint, designated VM, and support route must be resolved;
- student and cadre presentation builds must be inspected; and
- the module must receive technical, instructional, export, and approval review.

## Student Navigation

- [[02-modules/M00-course-introduction/02-student-notes|M00 Student Notes]]
- [[assets/exercise-files/m00-workstation-readiness-record|Workstation Readiness Record]]
- [[assets/exercise-files/m00-evidence-practice-record|Evidence Practice Record]]
- [[../../00-course/course-policies|Course Policies]]
- [[../../00-course/student-requirements|Student Requirements]]
- [[../../04-assessments/evidence-requirements|Evidence Requirements]]
- [[../../04-assessments/reporting/lightweight-evidence-report|Lightweight Evidence Report]]
