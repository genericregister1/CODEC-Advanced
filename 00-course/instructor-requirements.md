---
id: DOC-015
title: Instructor Requirements
type: instructor-requirements
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-17
tags:
  - cadre
  - instructor-readiness
  - governance
phase: course-wide
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Instructor Requirements

## Purpose

This document defines the roles, staffing baseline, preparation standards, delivery authority, validation responsibilities, and record-handling expectations for CODEC Advanced cadre.

## Role Model

| Role | Authority and responsibilities |
|---|---|
| TCOD course owner | Owns the permanent course baseline, content authority, release approval, patch approval, and support lifecycle. |
| Hosting organization | Sponsors the delivery, provides local administrative support and facilities, and coordinates partner requirements. It may not change the approved baseline without TCOD approval. |
| Chief instructor | Leads the active delivery, approves cadre assignments, controls schedule and delivery adaptations, directs student completion decisions, coordinates supporting units, and makes operational go/no-go calls. |
| Lead module instructor | Prepares and delivers an assigned module or capability area, rehearses demonstrations, coordinates lab requirements, uses approved materials, and records material issues. |
| Assistant instructor | Supports students, demonstrations, observations, and practical blocks. May independently deliver approved content when authorized by the chief instructor. |
| Range master | Owns technical readiness, isolation, availability, recovery, and safety of course networks, labs, devices, and the Phase 2 range. |
| Backend operator | Supports accounts, services, VPNs, file sharing, collaboration platforms, logging, scenario services, and technical recovery under range-master direction. |
| Technical reviewer | Conducts peer review of technical accuracy, repeatability, references, risks, evidence expectations, and version-sensitive material. |
| Team cadre coordinator | Supports one Phase 2 team, observes performance, facilitates deconfliction, and coordinates with scenario control without replacing student decision-making. |

The term **cadre** refers collectively to the instructional, range, backend, and designated control personnel supporting the course.

## Cohort and Staffing Baseline

| Parameter | Baseline |
|---|---|
| Standard cohort | 8–10 students |
| Exception ceiling | 12 students with chief-instructor approval |
| Normal minimum cadre for 10 students | 6 total personnel, including range and backend roles |
| Desired practical-block availability | Approximately 1 student-facing cadre member per 2 students |
| Additional developing instructors | Permitted after chief-instructor approval |

Dedicated range and backend personnel count toward total staffing but should not be treated as the primary student-support capacity. The chief instructor must confirm that the planned cadre can simultaneously support instruction, student assistance, range operations, scenario control, and recovery.

## Instructor Qualification Model

Formal certifications are welcomed but not mandatory. The chief instructor assesses suitability based on demonstrated knowledge, experience, teaching ability, preparation, and role fit. No individual is expected to hold every qualification.

### Desired Technical Experience

- Professional IT, cyber, or penetration-testing experience.
- Active Directory penetration-testing experience.
- Linux and Windows administration.
- Networking and service-enumeration fundamentals.
- VirtualBox, Proxmox, lab, and endpoint troubleshooting.
- Evidence collection and concise technical reporting.
- Familiarity with the approved course toolset and labs.

### Teaching Experience

Teaching ability is the most important qualification for student-facing instructors. Instructors should be able to:

- explain complex concepts clearly;
- demonstrate safely and repeatably;
- diagnose misconceptions from student evidence;
- provide progressive hints without unnecessarily replacing student reasoning;
- manage mixed experience levels;
- maintain professional and inclusive classroom conduct; and
- adapt delivery while preserving objectives and safety.

Range masters and backend operators may prioritize technical operations over teaching experience.

### Chief-Instructor Experience

The chief instructor should have participated in at least one prior CODEC Advanced delivery as cadre and must demonstrate the ability to coordinate instruction, technical operations, partner requirements, completion decisions, and scenario integration.

## Delivery Authorization

Instructor authorization is capability- and module-specific.

1. Proposed assignments are discussed by the cadre.
2. The cadre may vote or provide recommendations.
3. The chief instructor makes the final assignment and authorization decision.
4. An assistant instructor may deliver without direct supervision when approved for the applicable module or capability area.
5. Delivery authorization does not transfer authority to change course objectives, policy, or the TCOD-approved baseline.

## Mandatory Preparation Timeline

| Deadline | Required action |
|---|---|
| At least 1 month before delivery | Review prior student feedback, instructor AARs, known issues, improvement backlog, and material release changes. |
| At least 2 weeks before delivery | Review assigned content, prepare alternative activities, confirm dependencies, and identify required updates. |
| At least 1 week before delivery | Complete presentation review and resolve student-facing content defects. |
| At least 2 days before an activity | Rehearse demonstrations, verify tool versions, validate commands, confirm expected output, and test stop conditions. |
| At least 2 days before course start | Reset and validate local labs, workstations, accounts, networks, file sharing, VPN access, and instructor recovery procedures. |
| Before each delivery block | Confirm target state, presentation readiness, student prerequisites, evidence expectations, alternative activity, and escalation route. |
| Immediately after delivery | Capture material issues, student blockers, technical defects, and recommended changes. |
| Within 1 week after course closeout | Submit written cadre AAR input to the chief instructor. |

When a lab must be reset or restored mid-course, the range master and relevant instructor validate it again before student use.

## Demonstration Readiness

Every demonstration must have:

- a defined purpose tied to a module or course objective;
- an approved source and target environment;
- a tested starting state;
- current commands, tools, and references;
- expected results and evidence;
- known failure modes and recovery actions;
- explicit safety and stop conditions;
- a student-practice transition; and
- an approved alternative if the primary demonstration is unavailable.

Live improvisation against unvalidated infrastructure is prohibited.

## Student-Support Expectations

Instructors follow the progressive support model in [[00-course/delivery-and-teaching-method|Delivery and Teaching Method]]. Full solutions may be provided when required for safety, learning, or exercise continuity. During M12 and Phase 2, assistance that materially changes progress is recorded qualitatively.

Instructors must distinguish between:

- explaining a concept;
- directing attention to relevant evidence;
- pointing to a reference;
- providing a command or configuration hint;
- demonstrating a step; and
- providing a complete solution.

This record supports cadre judgment but is not converted into a numerical deduction.

## Validation and Go/No-Go Authority

A documented go/no-go decision is mandatory before student delivery.

| Area | Required sign-off |
|---|---|
| Course content baseline | TCOD course owner and chief instructor |
| Presentations | Chief instructor |
| Lab appliances and snapshots | Chief instructor and range master |
| Network isolation and routing | Range master |
| Student export | Chief instructor |
| M12 final practical | Chief instructor |
| Phase 2 scenario | TCOD course owner |
| Cohort POI and staffing | Chief instructor |

The go/no-go record must identify the release, cohort, date, responsible roles, open risks, accepted workarounds, and decision. A `no-go` remains in effect until the responsible authority documents resolution or formal acceptance.

## Operational Responsibilities During Delivery

Cadre must:

- coordinate through the chief instructor;
- use approved module guides, presentations, labs, and references;
- restate authorization and scope before offensive activity;
- monitor student safety, progress, workload, and policy compliance;
- enforce stop conditions;
- protect student and exercise information;
- maintain adequate student-facing coverage during practical work;
- escalate infrastructure issues to the range master;
- record material technical, policy, and delivery issues; and
- support daily recap, closeout, and next-day preparation.

Any cadre member may stop work for a security, scope, safety, policy, infrastructure, or emergency concern.

## Student Evaluation and Records

The course does not require numerical marks or a detailed remediation ledger. Cadre maintain only the records needed to support safe delivery, student assistance, completion decisions, and AAR activity.

Relevant records may include:

- attendance;
- module or practical observations;
- material assistance during M12 or Phase 2;
- directed remediation;
- evidence submissions;
- safety, scope, or conduct incidents;
- team participation observations; and
- final `Complete` or `Incomplete` decision.

Cadre must protect student records and use non-personal identifiers on lab and range systems. Real names may appear only on the access-controlled administrative or classroom platform.

## AAR and Improvement Duties

Student feedback is collected at course closeout. The cadre conducts an immediate discussion after delivery and provides written input to the chief instructor within one week. Material defects and recommendations are recorded in [[07-reviews/improvement-backlog|Improvement Backlog]] and managed through [[00-course/release-information|Release Information]].
