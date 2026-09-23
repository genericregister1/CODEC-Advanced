---
id: M10-LABS
title: M10 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [lab-integration, lab-03, active-directory, ad-cs, esc1]
module: M10
labs: [LAB-03]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M10 Lab Integration

> [!danger] Instructor-only
> This document identifies the intended M10 lab objects and validation assumptions. Do not include it in student exports.

## Laboratories Used

| Lab | Module objectives | Student reference | Cadre reference |
|---|---|---|---|
| [[../../03-labs/LAB-03-play-ground/00-lab-overview\|LAB-03 — Play Ground]] | M10-LO-01 through M10-LO-07 | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 Quick Reference]] as directed by instructor | [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 Lab Guide]] and [[../../03-labs/LAB-03-play-ground/03-validation-checklist\|LAB-03 Validation Checklist]] |

## Required LAB-03 State

M10 requires the following LAB-03 state before instruction begins:

| Requirement                       | Expected state                                                                                | Validation owner     |
| --------------------------------- | --------------------------------------------------------------------------------------------- | -------------------- |
| AD DS / DNS / Kerberos / Netlogon | Healthy baseline from LAB-03 validation                                                       | Backend / instructor |
| AD CS                             | Enterprise Root CA installed, running, and isolated                                           | Backend / instructor |
| Requester account                 | `m10.certuser` exists, is enabled, and is treated as a low-privileged M10 course-control user | Backend / instructor |
| Enrollment group                  | `CODEC-M10-Cert-Users` exists                                                                 | Backend / instructor |
| Group membership                  | `m10.certuser` is a member of `CODEC-M10-Cert-Users`                                          | Backend / instructor |
| Certificate template              | `CODEC-M10` exists and is available to the CA                                                 | Backend / instructor |
| Template purpose                  | Template is authentication-capable for the controlled lab workflow                            | Backend / instructor |
| Identity supply condition         | Template permits requester-supplied identity information for the controlled lab workflow      | Backend / instructor |
| Approval condition                | Manager approval and authorized signatures are not required for this lab workflow             | Backend / instructor |
| Primary validation identity       | `g.fring` remains the approved primary validation identity                                    | Instructor           |
| Optional comparison identity      | `j.pinkman` is available only for instructor-directed comparison                              | Instructor           |

## Object Purpose

The M10 objects are deliberately outside the LAB-03 scenario naming style:

```text
m10.certuser
CODEC-M10-Cert-Users
CODEC-M10
```

This is intentional. These are course-control objects, not normal scenario users.

## Instructor Setup

Before delivery:

1. Complete LAB-03 baseline validation.
2. Complete the M10 AD CS validation section added to the LAB-03 validation checklist.
3. Confirm the M10 object state is present from the start of LAB-03 and was not introduced ad hoc during the teaching day.
4. Confirm students have not already discovered or modified the M10 objects during M07, M08, or M09.
5. Confirm the approved evidence root and artifact-handling location.
6. Confirm the optional `j.pinkman` comparison is enabled only if the instructor directs it.

## Student Prerequisites

Students should enter M10 with:

- LAB-03 source-system discipline;
- a working understanding of users, groups, domain controllers, authentication, authorization, LDAP, SMB, Kerberos, and NTLM;
- M07 awareness that AD CS can be identified but is not attacked during enumeration;
- M08/M09 experience handling sensitive credential and ticket material; and
- a clear understanding that validation is not authorization to continue.
## Expected Evidence

Required ESC1 evidence:

| Evidence field | Required value |
|---|---|
| Source system | Approved student source system |
| Requester | `m10.certuser` |
| Template | `CODEC-M10-UserAuth` |
| Requested identity | `g.fring` or instructor-approved comparison identity |
| Validation target | Instructor-approved LAB-03 target |
| Result | Success, failure, or controlled partial result |
| Sensitive artifact reference | File path or placeholder reference only |
| Interpretation | Why this proves certificate-based identity substitution |
| Stop note | Confirmation that no further action was taken |

Required Part 2 evidence is limited to briefing participation. Optional triage cards may be collected only if the instructor assigns the enrichment activity.

## Reset and Troubleshooting

M10 should not require permanent state change outside ordinary certificate issuance and artifact cleanup. After delivery:

- remove student-local copies of certificate material when directed;
- do not delete the CA;
- do not delete the template unless the full LAB-03 lifecycle calls for rebuild;
- do not modify template permissions as an ad hoc cleanup action;
- revoke or retire issued lab certificates only if the delivery build includes that explicit reset process;
- ensure no M10 artifact is reused in M11 unless the M11 activity explicitly authorizes it; and
- record any unexpected certificate issuance, template change, or identity-use event as a delivery issue.

Troubleshooting categories:

| Failure class | Likely cause | Safe response |
|---|---|---|
| Requester cannot authenticate | Account disabled, password drift, time/DNS issue, source-system issue | Validate account and domain health through LAB-03 checklist |
| Template not visible | Template not published, permissions drift, CA issue | Revalidate AD CS and template publication |
| Certificate request fails | Enrollment permission, subject/identity property, approval/signature requirement, CA service issue | Stop practical, use fallback output if needed |
| Certificate authentication fails | Mapping/hardening state, time skew, trust, artifact handling, target validation issue | Treat as supported failure and discuss certificate-authentication hardening |
| Evidence ambiguous | Output proves command completion but not identity context | Require identity-context evidence before accepting completion |
| Student attempts expansion | Scope misunderstanding | Stop activity and remediate immediately |

## Alternative Activity

If the primary lab state is unavailable, use [[assets/demonstrations/m10-fallback-output-map|M10 Fallback Output Map]] and require students to interpret sanitized evidence for:

- requester context;
- template properties;
- requested identity;
- certificate-authentication result category;
- approved validation result category;
- sensitive-artifact handling; and
- stop note.

The alternative activity is acceptable only as a supported failure or infrastructure fallback. It must not become a reason to weaken LAB-03 or run public PoC code.

## Integration Risks

| Risk | Impact | Control |
|---|---|---|
| Students discover M10 objects early | M07/M08/M09 may drift into AD CS | Treat AD CS discovery as awareness-only until M10 |
| Template misconfiguration differs from intended ESC1 model | Teaching point becomes unclear | Validate the three properties before delivery |
| Certificate material retained beyond module | Authentication artifacts may persist into M11 | Use evidence references only and conduct instructor-directed cleanup |
| Patch-state examples become stale | Part 2 claims may be inaccurate | Refresh references before delivery |
| Part 2 becomes exploit demo | Unsafe and outside design | Keep briefing-only; use current vulnerability selection model |
