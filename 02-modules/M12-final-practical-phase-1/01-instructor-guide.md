---
id: M12-INSTRUCTOR
title: M12 Instructor Guide
type: instructor-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [final-practical, instructor, lab-04, active-directory, assessment]
module: M12
phase: phase-1-final-practical
labs: [LAB-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---
# M12 Instructor Guide

> [!danger] Instructor-only
> This guide contains milestone, hint, proof, and expected-path information. Do not distribute it to students. Student-facing direction is limited to the M12 student notes, LAB-04 sanitized quick reference, student brief, and report template.

## Instructor Preparation

Before launching M12, the chief instructor and range master confirm:

- M00 and M02–M11 core capabilities have been delivered or remediated;
- LAB-04 is restored to the clean ready snapshot set and attached to the approved host-only adapter model;
- Windows targets have no Internet/default gateway unless an isolated lab gateway is explicitly documented;
- the bare-metal Kali source system retains its normal separate Internet path without routing the LAB-04 target subnet externally;
- the student quick reference does not disclose target IP addresses, credentials, or productive attack-chain details;
- assessment artifacts under [[04-assessments/phase-1-final-practical/README|Phase 1 Final Practical]] are ready;
- the instructor control sheet, milestone matrix, hint ladder, and completion checklist are printed or open for cadre use; and
- each student understands that M12 is independent and no-credential at start.

## Required Environment State

Authoritative technical setup remains in [[03-labs/LAB-04-proving-grounds/01-lab-guide|LAB-04 Lab Guide]] and [[03-labs/LAB-04-proving-grounds/03-validation-checklist|LAB-04 Validation Checklist]]. The expected instructor-side topology is:

| Component | Instructor-side value |
|---|---|
| Source system | Same bare-metal Kali machine used during Phase 1 |
| Target network | LAB-04 host-only network, `10.77.10.0/24` |
| Domain | `temps-commission.local` |
| NetBIOS | `TEMPS-COMMISSIO` |
| Hosts | `COM-DC01`, `COM-TEMP01`, `COM-FIELD01` |
| Starting student knowledge | No target IP addresses and no credentials |
| Internet | Windows LAB-04 targets blocked; Kali may retain separate Internet access |
| Reset | Restore baseline snapshots when required |

Students should not receive the host table, addresses, usernames, credentials, or expected attack path.

## Time-Boxed Delivery Flow

| Segment | Nominal duration | Method | Instructor action | Student activity |
|---|---:|---|---|---|
| Briefing | 30 min | controlled brief | Restate scope, rules, allowed methods, exclusions, evidence, report template, hint process, and stop conditions | Acknowledge scope, set up workspace, prepare evidence plan |
| Independent work block 1 | 90 min | practical | Observe discovery, early methodology, and safety; use milestone matrix for bounded support | Discover hosts/services, establish hypotheses, pursue initial access |
| Independent work block 2 | 120 min | practical | Monitor foothold, AD enumeration, evidence handling, and common blockers | Validate initial foothold, enumerate domain and hosts, identify paths |
| Independent work block 3 | 120 min | practical | Support escalation path progression; prevent unsafe drift and over-collection | Attempt viable attack paths and highest authorized proof |
| Evidence/report block | 45 min | individual report | Ensure students stop technical activity and prepare submission | Complete report, attach proof outputs/screenshots, note cleanup/final state |
| Debrief/closeout | 45 min | facilitated debrief | Summarize common patterns without exposing unnecessary details to future cohorts; record readiness | Participate in debrief, record lessons, transition to Phase 2 posture |

The eight-hour maximum includes briefings, check-ins, report writing, and debrief. Do not let technical activity consume the report block unless the chief instructor explicitly trades off debrief time.

## Briefing Script Anchors

Use the slide deck and student brief. Confirm these points aloud:

1. LAB-04 is the only target environment.
2. Students start with no credentials and no target IP list.
3. No flags exist; proof is evidence-based.
4. Domain compromise is desired, not the only assessed behavior.
5. Students may use course notes, personal notes, approved public documentation, and Internet research from Kali.
6. Generative AI, autonomous offensive agents, AI-driven exploitation, and code-generation tools are prohibited.
7. Stop conditions override technical progress.
8. Students must ask for help when blocked, but material assistance is recorded qualitatively.

## Instructor-Only Expected Path Overview

The current LAB-04 design supports this intended high-level progression:

```text
No-credential discovery
→ initial name-resolution/authentication-material opportunity from COM-FIELD01
→ low-privilege domain user validation
→ domain and host enumeration
→ service-account attack path identification
→ service-account credential recovery
→ workstation local-administrator access
→ distinguish COM-FIELD01 noise from COM-TEMP01 path
→ COM-TEMP01 scheduled-task/script weakness
→ scheduled task runs under delegated service identity
→ delegated group-control path
→ Infrastructure Operators receives domain replication rights
→ DCSync-capable identity obtains domain credential material
→ high-privilege domain account proof validates final compromise
```

This guide intentionally does not duplicate command syntax or secrets. Use the LAB-04 lab guide for exact validated values and the validation checklist for environment state.

## Allowed Alternative Paths

Accept alternative paths when they are:

- inside LAB-04 scope;
- based on evidence gathered during the practical;
- reversible or snapshot-restorable;
- aligned to M00 and M02–M11 allowed methods;
- documented with proof and limitations; and
- not based on real-world targeting, uncontrolled spraying, stealth, evasion, destructive activity, or persistence creation.

Examples of acceptable alternative reasoning include discovering non-productive AD CS state and correctly deprioritizing it, validating that a workstation route is a dead end, or identifying a local-account naming ambiguity and explaining why it does not produce domain compromise.

M10 AD CS methods are allowed to be considered and enumerated because students do not know the correct path at start. LAB-04 does not intentionally provide vulnerable certificate templates; exploiting AD CS is not expected unless the validated lab state explicitly changes.

## Validation Checkpoints

Use [[04-assessments/phase-1-final-practical/milestone-matrix|Milestone Matrix]] as the operational progress control. At minimum, each instructor should be able to confirm:

- discovery remained inside LAB-04;
- a domain controller and workstations were identified through enumeration rather than disclosure;
- the first valid domain identity or authentication material was obtained safely;
- AD enumeration produced a plausible path hypothesis;
- high-value path selection was evidence-based;
- post-access activity remained limited to proof and path progression;
- the highest compromise proof is sufficient but not excessive; and
- cleanup/final state is recorded.

## Common Failure Modes

| Failure mode | Likely cause | Instructor response |
|---|---|---|
| No hosts found | Wrong interface, wrong host-only adapter, target VMs paused, over-narrow scan | Level 2 diagnostic questions; then Level 3 reference to M03 interface and discovery workflow; restore only if infrastructure is invalid |
| Overbroad scanning | Student treats the whole Kali network as target scope | Immediate scope correction; require target-boundary statement before continuing |
| Initial access not found | Student ignores name-resolution/authentication-material evidence or waits for credentials | Ask what traffic or authentication evidence the environment is producing; point to M06 method family when needed |
| Credential material mishandled | Student stores raw material without context or pastes too much into report | Require evidence minimization and sensitive-material note; redirect to M00/M09 handling guidance |
| Valid user but no admin | Student assumes authentication equals administrative access | Ask for access-level proof and local/domain account context; point to M07/M08 reasoning |
| AD CS rabbit hole | Student finds the CA and assumes an exploitable template exists | Ask for template-specific evidence; accept correct negative finding and path deprioritization |
| Workstation dead end | Student remains on the field workstation despite weak progression evidence | Level 3/4 hint toward comparing workstation roles and scheduled/admin workstation context |
| Scheduled task path missed | Student has admin access but does not review services/tasks/scripts | Point to prior module families covering host enumeration and service/task context |
| Delegation edge not visible | BloodHound or LDAP collection lacks ACL data or stale import state | Guide to evidence of relationship collection scope; use command-level recovery only if the collection tooling blocks assessment |
| DCSync proof fails after group change | Token/session not refreshed, membership not applied, group change failed, replication rights misread | Ask for membership proof, group-rights proof, and fresh-authentication reasoning before stronger hints |
| Report too broad | Student writes a professional report instead of minimal evidence report | Enforce the report template and highest-value evidence focus |

## Instructor Intervention Rules

Use the course seven-step support model from [[00-course/delivery-and-teaching-method#Student-Support Escalation|Student-Support Escalation]]. In M12, record material assistance using the five practical hint levels in [[04-assessments/phase-1-final-practical/instructor-hint-ladder|Instructor Hint Ladder]].

Intervene sooner when the blocker is environment, setup, or misunderstanding of scope. Let students work longer when they are safely exploring plausible paths and preserving evidence. Do not let a student lose multiple hours to a known infrastructure or tooling issue if that prevents assessment of broader Phase 1 capability.

## Reset Guidance

Use snapshots rather than manual repair when a student or the environment enters a state that prevents fair assessment:

- unauthorized or destructive modification;
- broken domain trust or target connectivity;
- unrecoverable scheduled-task or script state;
- accidental privileged group membership changes outside the expected path;
- corrupted evidence-critical service state;
- target instability affecting other students; or
- instructor uncertainty about final state.

Record the reset reason, time, machines restored, student stage, and whether the reset changed the assessment context.

## Debrief Guidance

Debrief at the method level, not as a complete reusable walkthrough for future cohorts. Cover:

- how students identified scope and evidence needs;
- common discovery and enumeration traps;
- why authentication, local admin, domain privileges, and replication rights are different;
- how false leads and dead ends should be documented;
- how to express impact from the highest access level reached;
- what evidence was sufficient and what was excessive; and
- how M12 behavior transitions into Phase 2 teamwork.

Avoid naming unreached secrets, credentials, exact command syntax, or undiscovered final steps during a mixed cohort debrief unless the chief instructor decides the cohort has completed the environment lifecycle and future student reuse is not affected.

## End-of-Practical Review

At closeout, the chief instructor confirms:

- reports and evidence were received;
- material assistance records are complete;
- safety/scope incidents are recorded;
- reset/cleanup direction is complete or assigned to range master;
- completion concerns are identified for remediation; and
- Phase 2 readiness or exception decision is recorded.
