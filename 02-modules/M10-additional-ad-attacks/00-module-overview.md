---
id: M10-OVERVIEW
title: M10 — Additional AD Attacks
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-22
tags: [active-directory, ad-cs, esc1, certificates, patch-state, lab-03]
module: M10
phase: phase-1
capability_area: active-directory
optional: false
duration_minutes: 120
concept_minutes: 45
demonstration_practice_minutes: 75
delivery_segments_minutes: [10, 15, 15, 20, 20, 15, 15, 10]
primary_course_objective: CO-11
reinforced_course_objectives: [CO-01, CO-02, CO-06, CO-10]
course_objectives: [CO-11, CO-01, CO-02, CO-06, CO-10]
poi_activities: [P1-M10-01, P1-M10-LAB]
labs: [LAB-03]
prerequisites: [M00, M02, M03, M04, M05, M06, M07, M08, M09]
enables: [M11, M12, P2-OPS]
module_objectives: [M10-LO-01, M10-LO-02, M10-LO-03, M10-LO-04, M10-LO-05, M10-LO-06, M10-LO-07]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M10 — Additional AD Attacks

## Purpose

M10 expands the Active Directory attack-path model beyond the credential, database, and Kerberos ticket material covered in M09. Students learn that domain impact can also emerge when certificate infrastructure issues authentication material incorrectly, and when patch state, service exposure, protocol hardening, or product behavior determines whether a vulnerability-driven path applies.

The module has two deliberately bounded parts:

1. a controlled AD CS ESC1 case study that demonstrates certificate-based identity trust failure; and
2. a briefing-level patch-state block that teaches students how to reason about recent Active Directory and Windows vulnerability examples without executing exploit walkthroughs.

M10 is not a broad Active Directory exploitation catalog. The required outcome is a defensible explanation of what the approved ESC1 proof demonstrates, why certificate issuance differs from password/hash/ticket abuse, how patch-state reasoning changes applicability, and where the module stops before M11 pivoting and persistence-awareness work.

## Operational Relevance

Active Directory security is not only about passwords, group membership, obvious delegation mistakes, or domain database material. Identity can also be created, represented, mapped, transformed, or accepted through supporting services. Active Directory Certificate Services is part of that identity control plane when certificates can be used for authentication.

Vulnerability-driven attack paths add a second professional decision requirement: a public exploit name does not prove applicability. Students must evaluate affected component, version, role, exposure, prerequisite access, patch or mitigation state, safe evidence, and course boundary before treating a vulnerability as practical.

## Scope

### Required capability

- Explain the M09-to-M10 transition from exposed/forged authentication material to newly issued authentication material.
- Explain why certificates can become Active Directory identity material.
- Define `ESC` as an AD CS escalation classification label and explain the ESC1 pattern at an introductory level.
- Identify the three ESC1 properties used in this course: authentication-capable certificate, requester-supplied identity, and low-privileged enrollment path.
- Execute only the instructor-approved ESC1 validation workflow using the authorized workflow and assigned LAB-03 identities.
- Validate the resulting identity context through one approved proof action, record minimum sufficient evidence, and stop.
- Treat certificate files, private keys, PFX files, tickets, and related authentication material as sensitive lab artifacts.
- Explain why Part 2 is a briefing-level patch-state activity rather than a second exploit demonstration.
- Read a vulnerability example and extract affected component, exposure, prerequisite, impact, patch or mitigation question, safe evidence, and boundary.
- Classify methods as required, demonstration, reference, optional enrichment, or excluded.
- Produce an M11 handoff that preserves the broader attack-path model without beginning pivoting or persistence.

### Supporting demonstration

- Instructor-directed comparison using `j.pinkman` may be used to reinforce that the issue is template identity selection, not one weak account.
- Instructor may show sanitized patch-state advisory examples and historical anchors such as noPac, Zerologon, PrintNightmare, or certificate-authentication hardening.
- Optional patch-state triage cards may be assigned when time permits, but they are enrichment, not a required defender-course deliverable.

### Explicit exclusions

- Requesting certificates for arbitrary users.
- Targeting `Administrator`, `krbtgt`, service accounts, unrelated scenario users, or any identity not assigned by the instructor.
- Modifying certificate templates, CA settings, enrollment agents, CA permissions, or domain-controller certificate-mapping behavior.
- AD CS relay, coercion, web-enrollment abuse, persistence certificates, golden certificates, or any additional ESC path outside the approved ESC1 case study.
- Running public proof-of-concept exploit code for current or historical CVEs in Part 2.
- Downgrading Windows, weakening the domain controller, disabling updates, changing hardening settings, testing denial of service, or reproducing public zero-days.
- Pivoting, tunneling, route manipulation, persistence, broad post-exploitation, broad lateral movement, or arbitrary data access.
- Storing raw private keys, PFX content, certificate blobs, reusable tokens, tickets, hashes, or secrets in general notes.

## Nominal Duration

**120 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M10-01` | M09 handoff, AD CS identity-trust model, ESC1 risk pattern, patch-state model, and method classification | 45 min |
| `P1-M10-LAB` | Controlled ESC1 validation, evidence capture, optional comparison/triage enrichment, and M11 handoff checks | 75 min |

Breaks, prior-module spillover, daily closeout, and M11 transition management are controlled by the POI outside this module allocation.

## Delivery Schedule

| Segment | Time | Outcome                                                                                                     |
|---|---:|---|
| M09 handoff and M10 boundary | 10 min | Students distinguish M09 credential/ticket material from M10 certificate issuance and patch-state reasoning |
| AD CS identity-trust model | 15 min | Students explain why certificates can represent identity in AD environments                                 |
| ESC and ESC1 model | 15 min | Students identify the three ESC1 properties and common misconceptions                                       |
| LAB-03 M10 setup and stop conditions | 20 min | Students understand requester, approved identity, template, sensitive artifacts, and prohibited actions     |
| Controlled ESC1 validation | 20 min | Students follow authorized practical workflow and validate only the approved identity impact                |
| Evidence and optional comparison | 15 min | Students record evidence, explain the result, stop, and observe optional comparison only if directed        |
| Patch-state briefing | 15 min | Students interpret vulnerability-driven AD risk without exploit execution                                   |
| M11 handoff and readiness check | 10 min | Students classify methods and articulate the boundary before post-exploitation                              |

Compression rule: preserve the M09 handoff, AD CS identity-trust model, ESC1 workflow, evidence, stop condition, and M11 handoff. Compress optional comparison and optional patch-state triage first.

## Prerequisites and Handoff

Students require:

- M00 authorization, safety, stop-work, evidence, and workstation discipline;
- M02 file-transfer and sensitive-artifact handling practice;
- M03 target/source validation and evidence habits;
- M04 exploitation validation and stop-boundary discipline;
- M05 Active Directory identity, authentication, authorization, group, domain-controller, LDAP, Kerberos, NTLM, and policy concepts;
- M06 initial Active Directory attack-vector context;
- M07 domain and host enumeration awareness, including AD CS identification as an awareness-only item;
- M08 credential-material handling and post-compromise attack outcomes; and
- M09 domain-compromise, Kerberos ticket, sensitive-material, and controlled validation boundaries.

The M09-to-M10 handoff is conceptual rather than a new technical foothold requirement:

```text
M09:
Use exposed or forged authentication material.

M10:
Get the environment to issue new authentication material.
```

M09 owns domain credential material, database-at-rest exposure, DCSync, and ticket-forgery interpretation. M10 owns the controlled AD CS ESC1 identity-issuance case study and patch-state briefing.

## Module Learning Objectives

| ID | Objective                                                                 | Condition                                                                                                                  | Standard                                                                                                                                                                                                           | Primary evidence |
| ------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- |
| **M10-LO-01** | Explain the M09-to-M10 transition and M10 operating boundary.             | Given M09 outputs, LAB-03 scope, and course stop-work rules.                                                               | Distinguishes credential/hash/ticket/database material from certificate issuance and vulnerability-driven patch-state exposure, and states the M10 stop conditions.                                                | Boundary note and instructor questioning |
| **M10-LO-02** | Explain why AD CS can affect Active Directory identity trust.             | Given an introductory AD CS model and examples of certificate-based authentication.                                        | Explains that certificates may represent user or computer identities and that AD CS can issue authentication material accepted by domain services.                                                                 | Immediate-feedback response |
| **M10-LO-03** | Identify the ESC1 risk pattern in the approved lab context.               | Given the assigned requester, template name, approved identity, and sanitized template-property evidence.                  | Identifies authentication capability, requester-supplied identity, low-privileged enrollment, lack of required approval/signatures in the lab workflow, and why the combination is unsafe.                         | Template interpretation entry |
| **M10-LO-04** | Perform the controlled ESC1 validation workflow.                          | Given LAB-03, `m10.certuser`, `CODEC-M10-UserAuth`, the approved primary identity, and instructor-governed workflow steps. | Performs only the approved requester-context, template-review, certificate-request, certificate-authentication, and validation sequence without expanding scope or replacing authorized workflow in course source. | ESC1 workflow observation and sanitized output references |
| **M10-LO-05** | Document ESC1 evidence and stop at the approved endpoint.                 | Given a successful, failed, or controlled partial validation result.                                                       | Records requester, template, requested identity, validation target category, result, sensitive-artifact reference, interpretation, and stop note without storing reusable authentication material.                 | ESC1 evidence table and stop note |
| **M10-LO-06** | Interpret patch-state and vulnerability-driven AD risk at briefing level. | Given selected recent or historical vulnerability examples, advisories, and instructor framing.                            | Extracts affected component, exposure, prerequisite, impact, patch or mitigation question, safe evidence, and course boundary without running exploit code.                                                        | Briefing discussion or optional triage card |
| **M10-LO-07** | Classify additional AD attack paths and hand off to M11.                  | Given the M06–M10 attack-path model and M11 boundary.                                                                      | Distinguishes credential, directory exposure, ticket, certificate, vulnerability, and operational paths; identifies excluded activity; and explains that pivoting/persistence belongs to M11.                      | Method-selection checklist and M11 handoff response |

## Supporting Knowledge and Demonstrations

The following content supports the objectives but is not a separately required performance objective:

- the broader ESC family beyond ESC1;
- certificate template administration concepts beyond the properties required to understand this module;
- certificate mapping and domain-controller hardening detail beyond briefing level;
- `j.pinkman` comparison identity when used by the instructor;
- current vulnerability examples that may be refreshed before delivery; and
- optional patch-state triage cards.

## Course and Program Mapping

| Relationship | Mapping |
|---|---|
| Primary course objective | [[../../00-course/course-objectives#CO-11\|CO-11]] — additional Active Directory and Windows attack paths involving AD CS identity trust and patch-state exposure |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01\|CO-01]] authorization/safety/evidence; [[../../00-course/course-objectives#CO-02\|CO-02]] source evaluation and communication; [[../../00-course/course-objectives#CO-06\|CO-06]] AD fundamentals; [[../../00-course/course-objectives#CO-10\|CO-10]] domain-compromise handoff |
| Required POI activities | `P1-M10-01`; `P1-M10-LAB` |
| Direct laboratory | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 — Play Ground]] |

## Downstream Enablement

M10 directly supports:

- M11 pivoting and persistence by expanding the attack-path model while preserving the boundary before controlled reachability, tunneling, persistence awareness, and cleanup;
- M12 final practical method selection, evidence discipline, and non-applicability reasoning;
- Phase 2 scenario planning where AD CS, patch state, or vulnerability-driven paths are approved by the scenario controller; and
- business-readable reporting language that distinguishes credential misuse, certificate issuance, and patch-state exposure.

## Completion Criteria

M10 is complete when the student can:

- explain why certificates can become authentication material;
- identify the ESC1 risk pattern without treating all AD CS as automatically compromised;
- explain why `m10.certuser` obtaining authentication material for the approved identity is significant;
- distinguish certificate issuance from password cracking, hash reuse, and ticket forgery;
- perform or interpret the controlled ESC1 workflow;
- capture evidence without storing reusable authentication material;
- stop after the approved validation action;
- explain why Part 2 does not execute public CVE exploit workflows;
- extract patch-state reasoning fields from a vulnerability example; and
- explain that M11 owns controlled pivoting, persistence awareness, tunneling, cleanup, and final-state control.

## Student Navigation

- [[02-modules/M10-additional-ad-attacks/02-student-notes|Student notes]]
- [[../../03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 quick reference]] as directed by the instructor
- M10 presentation package supplied by the instructor
- Evidence templates under [[assets/exercise-files/README|M10 exercise files]]
