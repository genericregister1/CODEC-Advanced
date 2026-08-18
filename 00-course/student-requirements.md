---
id: DOC-014
title: Student Requirements
type: student-requirements
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-07-30
tags:
  - students
  - prerequisites
  - attendance
  - equipment
phase: course-wide
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Student Requirements

## Eligibility and Intended Background

CODEC Advanced is designed for military personnel working in IT, cyber, SOF, or related operational-support roles. No prior cybersecurity employment, Active Directory administration, Windows administration, scripting, web-security, or virtualization experience is required.

Prerequisites are recommended and self-declared. There is no formal pre-course examination or enforced verification process.

## Minimum Knowledge Baseline

Before arrival, students should be able to:

### Linux Command Line

- navigate the Linux filesystem;
- identify and use common paths and files;
- run command-line tools and commands;
- read command help and follow written instructions; and
- create, move, copy, inspect, and remove files as directed.

### Networking

- explain the basic purpose of IPv4 addresses, subnet masks, gateways, and routing;
- distinguish common TCP and UDP use at an introductory level; and
- follow instructions that reference IP addresses, ports, protocols, and subnets.

No prior knowledge is required for DNS, HTTP, authentication concepts, Active Directory, Windows administration, scripting, virtualization, or cybersecurity fundamentals. Familiarity is beneficial but not assumed.

## Student Equipment

Students are not required to provide personal computing equipment. The delivery organization provides prepared course workstations, operating systems, virtual machines, accounts, networking, and approved tools.

The current reference workstation baseline is a Dell XPS-class laptop with an Intel Core i9 processor, 64 GB RAM, and Kali Linux 2026.2. This is a delivery-control reference, not a student procurement requirement. Exact hardware and software are recorded in the cohort build manifest.

Prepared workstations normally include:

- Kali Linux;
- Oracle VirtualBox or the approved virtualization platform;
- LAB-01 through LAB-04 deployed locally and connected through approved host-only networks;
- approved assessment tools and supporting files;
- browser, text editor, Markdown tooling, and presentation access;
- internal Gitea access for approved course resources;
- classroom file-sharing and collaboration access; and
- WireGuard or another approved VPN configuration for the Phase 2 range.

Reference target environments may include Windows 10 Pro or LTSC, Windows 11 Pro or Enterprise, Windows Server 2022, Windows Server 2025, Ubuntu 20.04, and Ubuntu 24.04. Cohort-specific versions are controlled through the lab and release manifests.

## Accounts, Access, and Permissions

Students receive the accounts required for course platforms and services.

- Local administrator or root access is provided on the assigned workstation.
- Course and lab accounts use non-personal identifiers such as `student01` where practical.
- MFA is not required unless a cohort-specific service requires it.
- Internet access is available through the approved split-tunnel design for research only.
- VPN certificates and configurations are prepared by backend personnel; students do not independently provision them.
- Students may install or update tools only within course policy and after obtaining required approval. The delivered workstation should already contain everything required for successful participation.
- Personal accounts, personal systems, personal storage services, and unapproved personal equipment must not interact with course networks, labs, or the range.

## Attendance and Participation

- Students must attend at least 90% of scheduled course activity unless the chief instructor approves an exception.
- Attendance and participation in M12 and Phase 2 are mandatory.
- Late arrival, missed blocks, and remediation are handled individually by the chief instructor.
- Missed practical work may require remediation during study-hall periods, after normal class hours, or on designated reserve or rest days.
- Students must participate meaningfully in practical work, team activity, evidence collection, reporting, and directed remediation.

## Required Deliverables

Students submit Markdown files through the approved classroom platform, collaboration platform, or file share as directed.

| Deliverable | When required | Baseline content |
|---|---|---|
| Lightweight evidence report | Selected modules and M12 | Target, time, action, relevant result, interpretation, and outcome |
| Worksheet | Where assigned | Completed task-specific observations or decisions |
| Practical summary | Where assigned and for M12 | Objective, approach, outcome, limitations, and next action |
| Attack-path description | M12 and applicable Phase 2 reporting | Initial compromise, relationships, techniques, escalation, and final compromise |
| Phase 2 daily team report | Each scenario day or directed reporting cycle | Activity, findings, intelligence, effects, blockers, priorities, and coordination needs |
| Phase 2 final report and briefing | Scenario closeout | Approach, principal findings, attack path, coordinated activities, intelligence contribution, and final compromise |

Daily personal notes are encouraged but are not a formal deliverable. Cleanup confirmation is recorded only when directed by the lab or scenario authority.

## Student Responsibilities

Students must:

- review and comply with [[00-course/course-policies|Course Policies]];
- use only assigned systems, accounts, networks, targets, time windows, and techniques;
- immediately report unexpected systems, credentials, data, connectivity, malware, instability, or damage;
- protect course credentials, evidence, and controlled material;
- maintain professional conduct and support a safe learning environment;
- follow instructor, range-master, and scenario-control direction;
- preserve sufficient evidence to support reported findings;
- use only approved storage and transfer methods; and
- return or surrender course equipment and removable media as directed.

## Research, Collaboration, and AI

During Phase 1, students may use course notes, quick references, personal notes, search engines, public documentation, forums, and public walkthroughs. Peer assistance is permitted. Generative AI, autonomous offensive agents, AI-driven exploitation, and code-generation tools are prohibited.

During Phase 2, teamwork is mandatory. AI or code-generation capability may be used only after explicit chief-instructor authorization and only within the approved environment and rules of engagement.

## Classroom and Facility Baseline

The hosting organization is responsible for a suitable facility. The baseline is a well-ventilated classroom with sufficient space for students and cadre, reliable electrical power, stable networking, large displays or projectors, and a separate area for cadre coordination and backend equipment where practicable.

## Accessibility and Language Support

Accessibility, language support, and local accommodation arrangements are the responsibility of the hosting organization. Requirements should be coordinated with the chief instructor before delivery where practicable and must preserve safety, authorization, and course integrity.

## Completion

Meeting prerequisites or attendance alone does not guarantee completion. The complete decision model is defined in [[00-course/assessment-strategy|Assessment Strategy]].
