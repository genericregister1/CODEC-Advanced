---
id: DOC-011
title: Course Overview
type: course-overview
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-08-19
tags:
  - course-definition
  - overview
course_code: COD-ADV-SVK-01
course_title_short: CODEC Adv.
phase: course-wide
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Course Overview

## Course Identity

| Field                  | Value                                      |
| ---------------------- | ------------------------------------------ |
| Official title         | CODEC Advanced                             |
| Approved short title   | CODEC Adv.                                 |
| Catalogue entry        | `COD-ADV-SVK-01`                           |
| Permanent course owner | TCOD                                       |
| Formal context         | Military and government partner training   |
| Delivery language      | English, US usage, Ukrainian (interpreted) |
| Formal outcome         | Certificate of Completion                  |

## Course Aim

Develop the technical knowledge, practical skills, professional judgment, and collaborative capabilities required to plan, conduct, adapt, and document authorized penetration testing activities across network, Active Directory, Windows, and web application environments. Students apply structured workflows from initial discovery and enumeration through exploitation, post-exploitation, validation of compromise, and reporting while complying with authorization, scope, safety, evidence-handling, and exercise-coordination requirements.

## Purpose and Operational Context

CODEC Advanced supports partner-country resilience and the development of Special Operations Forces and other military personnel who must operate in the cyber domain and provide effects in support of wider units and operations. It establishes a practical foundation in penetration testing of common Windows domain environments, introduces supporting network and web capabilities, and gives students a structured direction for continued professional study.

The course broadens the SOF tactical cyber operator toolkit but is not formally dependent on the CODEC Basic curriculum. The culminating Phase 2 exercise integrates student teams with supporting exercise elements so that technical findings, access, intelligence, and coordinated effects contribute to a wider operational scenario.

## Target Audience

The course is designed for military personnel working in IT, cyber, SOF, or related operational-support roles. Prior cybersecurity employment is not required, though relevant experience is beneficial. Students are expected to have basic Linux command-line and IPv4 networking knowledge as defined in [[00-course/student-requirements|Student Requirements]].

| Cohort parameter | Baseline |
|---|---|
| Standard cohort | 8–10 students |
| Target cohort | 10 students |
| Absolute exception ceiling | 12 students with chief-instructor approval |
| Delivery format | In person |
| Prior Active Directory experience | Not required |
| Prior Windows administration experience | Not required |

## Delivery Baseline

CODEC Advanced is an intensive course planned for approximately three weeks. The active cohort schedule owns exact dates, block durations, and cohort-specific adaptations; the student-safe reference structure is described in [[01-program/program-overview|Program Overview]].

- Five to six instructional days may be scheduled each week.
- Saturdays are part of the standard intensive-delivery model.
- Normal instructional days are approximately 8–10 hours.
- Administrative in-processing, graduation, setup, teardown, and instructor AAR periods are not counted as instructional hours.
- The Phase 2 range may remain available continuously for approximately seven to nine days; teams manage shifts, handovers, and rest rather than working continuously.

Cadre maintain approved schedule variants and instantiate the selected pattern in the active cohort schedule.

## Course Structure

### Phase 1 — Foundation, Practice, and Individual Integration

Phase 1 combines concept instruction, demonstrations, guided practice, independent practice, immediate-feedback checks, and isolated laboratories. Students progress from course policy and operating discipline through information gathering, file transfers, scanning, exploitation, Active Directory fundamentals, initial access, post-compromise activity, domain compromise, and post-exploitation.

Phase 1 concludes with [[02-modules/M12-final-practical-phase-1/00-module-overview|M12 — Final Practical: Phase 1]], an individual Active Directory full mission profile conducted in LAB-04 over one full instructional day.

### Phase 2 — Integrated Scenario Exercise

Phase 2 is a seven-to-nine-day team exercise conducted on a shared cyber range. Students plan and execute a scenario-based penetration test, coordinate with supporting exercise elements, collect and communicate evidence and intelligence, adapt to changing conditions, and produce daily and final team reporting. [[02-modules/M13-web-application-enumeration/00-module-overview|M13 — Web Application Enumeration]] and [[02-modules/M14-find-and-exploit-common-web-vulnerabilities/00-module-overview|M14 — Find and Exploit Common Web Vulnerabilities]] are delivered during the Phase 2 window as a controlled instructional pause at a scenario-appropriate point; scenario operations then resume.

## Major Capability Areas

1. Authorization, safety, evidence, and operating discipline.
2. Information gathering and assessment-relevant communication.
3. File-transfer operations across supported systems.
4. Network discovery, scanning, service enumeration, and prioritization.
5. Introductory vulnerability validation and exploitation.
6. Active Directory architecture and identity fundamentals.
7. Active Directory initial-access techniques.
8. Post-compromise directory and host enumeration.
9. Credential use, credential extraction, privilege abuse, lateral movement, and attack-path execution.
10. Domain compromise, controlled privileged impact, and reversible persistence demonstrations.
11. Vulnerability-based attacks affecting Active Directory and supporting Windows services.
12. Pivoting, post-exploitation, cleanup, restoration, and reporting.
13. Independent end-to-end Active Directory penetration testing.
14. Web application and asset enumeration.
15. Validation of common web application vulnerabilities.
16. Collaborative, scenario-based penetration testing integrated with supporting operational elements.

The measurable conditions and standards are defined in [[00-course/course-objectives|Course Objectives]].

## Terminal Capability

By course completion, a student should be able to:

- conduct a supervised introductory Active Directory penetration test;
- conduct an independent end-to-end assessment in a prepared training environment;
- discover and enumerate networks, hosts, services, Active Directory relationships, and web applications;
- identify, execute, troubleshoot, and document introductory exploitation and post-compromise workflows;
- validate attack paths and domain-level compromise within approved scope;
- contribute effectively to a small penetration-testing team during a complex scenario;
- coordinate technical information, access, or effects with supporting exercise elements; and
- produce concise Markdown-based evidence, attack-path descriptions, practical summaries, daily reports, and final team reporting.

The course does not qualify students to independently plan or conduct an unsupervised real-world engagement. Real-world activity requires separate organizational authorization, mission-specific planning, legal review, rules of engagement, technical supervision, and risk controls.

## Scope and Exclusions

### Included Under Controlled Conditions

- Social engineering against designated exercise role players through pre-approved channels.
- Wireless testing against isolated, course-owned or explicitly approved infrastructure.
- Reversible persistence demonstrations on designated systems when expressly authorized.
- Destructive or denial-of-service activity only when written scenario-specific rules of engagement authorize it against disposable targets under range-master oversight.

### Excluded from the Course Baseline

- Advanced exploit development.
- Malware development.
- Command-and-control infrastructure design or operation.
- General-purpose stealth, evasion, or persistence against production defenses.
- Physical security testing.
- Cloud-security testing.
- Mobile-security testing.
- Uncontrolled testing of public or external systems.
- Full professional penetration-test report production.
- Any activity outside instructor-approved systems, sources, techniques, and time windows.

## Completion Overview

A student is awarded a Certificate of Completion only when the cadre records an overall outcome of **Complete**. The baseline requires:

- at least 90% attendance unless the chief instructor approves an exception;
- mandatory attendance and meaningful participation in M12 and Phase 2;
- participation in required practical activities and directed remediation;
- submission of required individual and team evidence;
- compliance with scope, safety, rules of engagement, and course conduct requirements;
- no unresolved serious conduct or security violation; and
- cadre consensus that the student demonstrated satisfactory engagement and foundational capability across the course.

There is no numerical grade. Detailed decision rules are defined in [[00-course/assessment-strategy|Assessment Strategy]].

## Distribution and Sensitivity

CODEC Advanced is strictly unclassified controlled training material.

- Approved partners may receive the complete repository or specifically approved packages.
- Students receive only generated, approved student material: the baseline course package and, when applicable, separately generated scenario packages or release bundles controlled by scenario cadre.
- Course content is not publicly licensed or publicly distributed.
- Public or external onward redistribution requires TCOD approval.
- Personal names, internal approval discussions, cadre-only notes, source-control details, credentials, lab appliances, and scenario-control material must not be included in the student export.

See [[00-course/course-policies|Course Policies]] for student-applicable controls. Cadre maintain the controlling release and approval record separately.

## Framework Context

MITRE ATT&CK and the Cyber Kill Chain may be used to explain technical context, sequence, and adversary behavior. The course does not claim formal accreditation, certification alignment, or external-framework compliance.
