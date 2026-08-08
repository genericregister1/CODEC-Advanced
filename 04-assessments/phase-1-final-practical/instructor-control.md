---
id: P1-FP-CONTROL
title: Phase 1 Final Practical Instructor Control
type: instructor-control
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-08
tags: [instructor-control, final-practical, lab-04]
phase: phase-1-final-practical
module: M12
---
# Phase 1 Final Practical Instructor Control

> [!danger] Instructor-only
> Do not distribute. This document summarizes control points and proof expectations. Exact commands, credentials, and lab setup remain authoritative in the LAB-04 lab guide and validation checklist.

## Cohort Configuration

| Field | Value |
|---|---|
| Cohort/date |  |
| Chief instructor |  |
| Range master |  |
| Lab snapshot set |  |
| Start time |  |
| Technical stop time |  |
| Report due time |  |
| Debrief time |  |
| Allowed references | Course notes, personal notes, approved public docs, instructor-provided references |
| Prohibited references | Generative AI, autonomous offensive agents, AI-driven exploitation, code-generation tools |
| Student-facing materials issued | Student brief, sanitized LAB-04 quick reference, report template, M12 slides |

## Mandatory Controls

- [ ] M00 and M02–M11 core coverage confirmed.
- [ ] M12 go/no-go recorded before launch.
- [ ] LAB-04 restored and validated.
- [ ] Student quick reference verified as sanitized.
- [ ] Students briefed that no target IPs or credentials are provided.
- [ ] Scope, exclusions, stop conditions, and reporting deadline stated aloud.
- [ ] Instructor staffing and support roles assigned.
- [ ] Evidence-submission path tested.

## Expected Path Overview

The expected path is summarized for instructor situational awareness only:

```text
Discover LAB-04 → obtain first valid domain user → enumerate domain/hosts → recover service-account access → identify workstation-local admin path → distinguish noise/dead ends → identify COM-TEMP01 scheduled task/script weakness → leverage delegated service identity to modify delegated group → use resulting replication rights for domain-level proof → validate high-privilege domain compromise with minimum sufficient evidence.
```

Use [[03-labs/LAB-04-proving-grounds/01-lab-guide|LAB-04 Lab Guide]] for exact tested path details and [[03-labs/LAB-04-proving-grounds/03-validation-checklist|LAB-04 Validation Checklist]] for go/no-go.

## Proof Expectations

| Proof area | Sufficient evidence | Excessive or discouraged evidence |
|---|---|---|
| Discovery | Host/service inventory and tool output excerpts | Full unfiltered scan dumps in the report |
| Initial foothold | Evidence of valid identity or authentication material and its source context | Unredacted reusable secrets pasted broadly |
| AD enumeration | Users/groups/computers/relationships relevant to path choice | Bulk directory dumps without interpretation |
| Workstation access | Identity, host, privilege/access level, and service reachability proof | Broad file browsing or unrelated data collection |
| Delegated path | Evidence that a relationship or task context changes access state | Long command transcripts without conclusion |
| Domain-level proof | Minimum proof of replication/domain compromise or high-privilege validation | Full credential material pasted into report |
| Partial outcome | Clear blocker, evidence, troubleshooting, and next action | Unsupported claim that the lab was impossible |

## AD CS Handling

Students may enumerate and reason about AD CS because M10 is within the allowed Phase 1 method foundation. LAB-04 does not intentionally contain a vulnerable certificate template. Treat correct identification of non-productive AD CS state as valid reasoning, not failure.

Escalate only when a student is blocked by tool syntax or collection interpretation rather than by legitimate uncertainty. Do not imply that an AD CS exploit exists.

## Intervention Record

| Time | Student | Stage | Hint level | Assistance summary | Material impact? | Instructor |
|---|---|---|---|---|---|---|
|  |  |  |  |  | Yes / No |  |

## Incident / Stop-Condition Record

| Time | Student | Condition | Action taken | Reset required? | Chief instructor review |
|---|---|---|---|---|---|
|  |  |  |  | Yes / No |  |

## Reset Record

| Time | Student / instance | Machines restored | Reason | Progress stage | Assessment note |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Closeout Record

- [ ] Technical activity stopped.
- [ ] Reports received.
- [ ] Evidence packages received or exceptions recorded.
- [ ] Material assistance records complete.
- [ ] Safety/scope incidents reviewed.
- [ ] Reset/cleanup assigned to range master.
- [ ] Phase 2 readiness concerns recorded.
