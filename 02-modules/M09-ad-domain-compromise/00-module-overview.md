---
id: M09-OVERVIEW
title: M09 — AD Domain Compromise
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-22
tags: [active-directory, domain-compromise, kerberos, credential-material, lab-03]
module: M09
phase: phase-1
capability_area: domain-compromise
optional: false
duration_minutes: 180
concept_minutes: 60
demonstration_practice_minutes: 120
delivery_segments_minutes: [10, 15, 25, 10, 20, 30, 15, 25, 15, 10, 5]
primary_course_objective: CO-10
reinforced_course_objectives: [CO-01, CO-03, CO-06, CO-08, CO-09]
course_objectives: [CO-10, CO-01, CO-03, CO-06, CO-08, CO-09]
poi_activities: [P1-M09-01, P1-M09-LAB]
labs: [LAB-03]
prerequisites: [M00, M02, M03, M04, M05, M06, M07, M08]
enables: [M10, M11, M12, P2-OPS]
module_objectives: [M09-LO-01, M09-LO-02, M09-LO-03, M09-LO-04, M09-LO-05, M09-LO-06, M09-LO-07, M09-LO-08, M09-LO-09, M09-LO-10, M09-LO-11]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 — AD Domain Compromise

## Purpose

M09 introduces domain compromise as the point where individual credential use becomes enterprise-scale identity control. Students compare the main ways domain credential material can be obtained in the authorized LAB-03 Active Directory environment, including DCSync, `NTDS.dit` exposure, and backup-privileged access through the M08 `ehrmantraut` handoff. The module then connects that material to golden and silver ticket concepts, controlled validation, evidence handling, and the transition to M10.

M09 is not an invitation to continue attacking everything that becomes reachable. The required outcome is a defensible explanation of what each domain-compromise path proves, what evidence is sufficient, what sensitive material must not be overexposed, and where the module stops.

## Operational Relevance

Domain compromise affects the identity control plane. Domain controllers, KRBTGT material, replication rights, privileged groups, backup-related access to domain-controller material, and service-account keys are not ordinary assets. They can affect authentication and authorization across the domain. M09 teaches students to recognize this impact, validate it in a bounded way, and preserve evidence without turning lab output into an unrestricted credential dump.

## Scope

### Required capability

- Confirm the M08-to-M09 handoff, including `ehrmantraut` effective Backup Operators and Remote Management Users membership on `hermanos-dc`.
- Explain the domain-compromise impact model and Tier 0 risk model.
- Execute the approved Impacket DCSync workflow using instructor-governed workflow.
- Interpret the instructor-demonstrated Mimikatz DCSync variant without treating it as a full operator manual.
- Explain `NTDS.dit` as a database-at-rest compromise path and identify why supporting artifacts such as SYSTEM hive material matter.
- Execute the approved backup-mediated `NTDS.dit` path using the prepared student script template and the `ehrmantraut` handoff.
- Extract and interpret approved offline domain hash material using only the approved workflow.
- Explain domain hash exposure and domain-takeover implications without recording raw secrets in general notes.
- Execute the Linux-based golden ticket workflow where the lab state and instructor workflow support it.
- Compare golden and silver tickets, including domain-wide versus service-specific scope.
- Validate impact through the smallest approved LAB-03 proof action and stop.
- Produce a sanitized M10 handoff record.

### Supporting demonstration

- Mimikatz DCSync as a comparison to the Impacket path.
- Silver ticket validation as an instructor demonstration, with optional student execution only when time and student readiness allow.
- Windows tooling awareness for Rubeus, Mimikatz, and PowerView as concept-level reference only.

### Explicit exclusions

- Public, production, third-party, or unassigned systems.
- Pivoting, proxychains, Ligolo-ng, tunnel setup, route manipulation, or segmented-network operations.
- AD CS compromise.
- Persistence execution, broad post-exploitation, broad lateral movement, or uncontrolled data access.
- Blue-team recovery, enterprise remediation, or full incident-response procedure.
- Bypass, evasion, stealth, obfuscation, control defeat, payload mutation, or antivirus/EDR bypass.
- Full Kerberos theory, full Active Directory administration, or full Mimikatz operator training.
- Storing raw hashes, keys, tickets, or credential dumps in general student notes.

## Nominal Duration

**180 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M09-01` | Domain-compromise strategy, credential-material model, `NTDS.dit` handling, ticket-forgery context, validation model, and evidence boundaries | 60 min |
| `P1-M09-LAB` | DCSync, backup-mediated `NTDS.dit` exposure, offline interpretation, golden-ticket proof, silver-ticket comparison, controlled validation, evidence, and checks | 120 min |

Breaks, prior-day recap, M08 spillover, daily closeout, and M10/M11 transitions are controlled by the POI outside this module allocation.

## Delivery Schedule

| Segment | Time | Outcome                                                                                |
|---|---:|---|
| M08 handoff, scope, and evidence root | 10 min | Confirm `ehrmantraut`, LAB-03 boundaries, and sensitive-material rules                 |
| Domain-compromise and Tier 0 model | 15 min | Explain why identity-control-plane material has enterprise-scale impact                |
| Impacket DCSync | 25 min | Execute and interpret the replication-path workflow                                    |
| Mimikatz DCSync comparison | 10 min | Interpret an instructor demonstration as a variant, not a student operator requirement |
| `NTDS.dit` and supporting artifacts | 20 min | Compare replication-path and database-at-rest compromise paths                         |
| Backup-mediated `NTDS.dit` exposure | 30 min | Execute the `ehrmantraut` Backup Operators path using prepared workflow                |
| Offline extraction and domain hash exposure | 15 min | Interpret output categories without overexposing secrets                               |
| Golden ticket | 25 min | Execute the Linux primary path and validate bounded impact                             |
| Silver ticket comparison | 15 min | Demonstrate service-specific scope and SPN/key alignment                               |
| Controlled Impact Validation | 10 min | Perform the smallest approved proof and stop                                           |
| Evidence and M10 handoff | 5 min | Consolidate a sanitized handoff note                                                   |

Compression rule: if the cohort runs behind schedule, keep DCSync, `NTDS.dit`/Backup Operators, golden ticket, controlled validation, and evidence. Compress Mimikatz DCSync and silver ticket to instructor demonstration and comparison only.

## Prerequisites and Handoff

Students require:

- M00 authorization, safety, stop-work, evidence, and workstation discipline;
- M02 file-transfer and artifact-handling practice;
- M03 scanning and enumeration evidence habits;
- M04 validation and stop-boundary discipline;
- M05 Active Directory, domain controller, Kerberos, NTLM, LDAP, SMB, WinRM, account, group, and permission concepts;
- M06 initial LAB-03 credential or foothold context;
- M07 domain and host enumeration outputs; and
- M08 credential-material handling, post-compromise attack outcomes, and `ehrmantraut` handoff.

The normal M09 starting state is:

```text
M08 complete
+ LAB-03 domain context
+ instructor-confirmed evidence root
+ `ehrmantraut` effective on `hermanos-dc` as Backup Operators and Remote Management Users
```

M08 owns creation or validation of the `ehrmantraut` state. M09 owns using that state to demonstrate backup-mediated `NTDS.dit` exposure and domain-compromise interpretation.

## Module Learning Objectives

| ID            | Objective                                                                      | Condition                                                                                               | Standard                                                                                                                                  | Primary evidence                            |
| ------------- | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| **M09-LO-01** | Explain the M08-to-M09 transition and domain-compromise boundary.              | Given LAB-03 scope, M08 evidence, and the `ehrmantraut` handoff.                                        | Distinguishes post-compromise attack outcomes from domain-compromise proof and states M09 stop conditions.                                | Handoff check and boundary note             |
| **M09-LO-02** | Explain Tier 0 credential-material risk.                                       | Given AD domain, DC, KRBTGT, replication, backup, and privileged-group examples.                        | Identifies why domain controllers, KRBTGT, replication rights, Backup Operators, and privileged groups affect the identity control plane. | Immediate-feedback response                 |
| **M09-LO-03** | Execute and interpret DCSync using the approved Impacket path.                 | Given authorized LAB-03 credential material and instructor-governed workflow.                           | Runs only the approved workflow, records output references, masks sensitive values, and explains replication-path impact.                 | DCSync evidence record                      |
| **M09-LO-04** | Interpret Mimikatz DCSync as a demonstrated variant.                           | Given instructor demonstration and sanitized output categories.                                         | Explains the conceptual equivalence to replication abuse without treating Mimikatz as unrestricted operator training.                     | Demonstration interpretation note           |
| **M09-LO-05** | Explain `NTDS.dit` exposure as a database-at-rest path.                        | Given domain-controller storage context and supporting-artifact model.                                  | Explains why the database and matching supporting material matter and how this differs from DCSync.                                       | DCSync-versus-NTDS comparison               |
| **M09-LO-06** | Execute backup-mediated `NTDS.dit` exposure through the `ehrmantraut` handoff. | Given `ehrmantraut` effective Backup Operators and Remote Management Users membership on `hermanos-dc`. | Uses the prepared workflow diskshadow/robocopy/download workflow and records controlled evidence.                                         | Backup-path evidence record                 |
| **M09-LO-07** | Extract and interpret domain hash exposure from approved offline material.     | Given `NTDS.dit` and supporting material produced in LAB-03.                                            | Runs only the approved  extraction workflow and explains domain-takeover implications without dumping secrets into notes.                 | Offline extraction interpretation           |
| **M09-LO-08** | Create and validate a golden-ticket proof at M09 depth.                        | Given approved domain name, domain SID, impersonated identity category, and KRBTGT material.            | Uses the Linux primary path, validates only the approved target/action, and explains domain-trust impact.                                 | Golden-ticket validation record             |
| **M09-LO-09** | Explain silver-ticket scope and compare it to golden-ticket impact.            | Given service-account or machine-account key context and the approved CIFS/SMB service workflow.        | Explains service-specific scope, SPN/key alignment, and validation limits; executes only if used as optional expansion.                   | Demonstration comparison or optional result |
| **M09-LO-10** | Perform Controlled Impact Validation and stop.                                 | Given one approved validation target and evidence requirements.                                         | Proves the expected identity/control impact with the smallest sufficient action and stops before M10/M11 activity.                        | Controlled validation proof                 |
| **M09-LO-11** | Produce a sanitized M10 handoff.                                               | Given all M09 results and limitations.                                                                  | Summarizes technique, context, result, evidence path, sensitive-handling choices, and next boundary without raw secrets.                  | M10 handoff note                            |

## Course and Program Mapping

| Course objective                                                                                                                                             | M09 relationship                                                                                                                                                                                                                                            |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[../../00-course/course-objectives#CO-10 — Domain Compromise and Controlled Privileged Impact\|CO-10 — Domain Compromise and Controlled Privileged Impact]] | Primary implementation through domain credential-material handling, ticket-forgery proof, and controlled privileged impact validation. Legacy persistence wording is treated as deferred course-objective drift and is recorded in the improvement backlog. |
| CO-01                                                                                                                                                        | Reinforced through authorization, scope, stop-work, and sensitive-material controls.                                                                                                                                                                        |
| CO-03                                                                                                                                                        | Reinforced through artifact transfer and evidence-handling requirements.                                                                                                                                                                                    |
| CO-06                                                                                                                                                        | Reinforced through AD, Kerberos, DC, account, group, and authorization concepts.                                                                                                                                                                            |
| CO-08                                                                                                                                                        | Reinforced through reuse of M07 domain and BloodHound/LDAP context.                                                                                                                                                                                         |
| CO-09                                                                                                                                                        | Reinforced through reuse of M08 credential material and `ehrmantraut` handoff.                                                                                                                                                                              |

## Laboratory Relationship

M09 uses [[../../03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 — Play Ground]]. The practical target is the assigned isolated `lospollos.local` environment. The default validation target is `hermanos-dc`. The default controlled proof action is bounded Kerberos-authenticated SMB/CIFS validation against `hermanos-dc`; remote command validation is used only when the instructor explicitly authorizes the existing workflow.

M09 does not rebuild LAB-03. It adds only minimal M09 quick-reference and validation-checklist support.

## Completion Criteria

A student is ready to leave M09 when they can:

- explain domain compromise as identity-control-plane impact;
- distinguish DCSync, `NTDS.dit`, backup-mediated exposure, golden tickets, and silver tickets;
- execute the required Impacket DCSync and backup-mediated `NTDS.dit` workflows under instructor-governed commands;
- handle hashes, keys, tickets, and extracted material as sensitive lab artifacts;
- validate golden-ticket impact with the smallest approved proof action;
- interpret silver-ticket scope and SPN/key alignment;
- produce a concise evidence package and M10 handoff; and
- stop before persistence, pivoting, AD CS compromise, broad lateral movement, or recovery activity.

## Student Navigation

- [[02-modules/M09-ad-domain-compromise/02-student-notes|Student notes]]
- [[03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 quick reference]]
- M09 presentation package supplied by the instructor
