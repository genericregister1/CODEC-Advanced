---
id: P1-FP-HINTS
title: M12 Instructor Hint Ladder
type: hint-ladder
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-08
tags: [hint-ladder, final-practical, instructor]
phase: phase-1-final-practical
module: M12
---
# M12 Instructor Hint Ladder

> [!danger] Instructor-only
> Do not distribute. Use this ladder to keep support bounded, progressive, and consistently recorded.

## Relationship to Course Support Model

The course authoritative support sequence is seven steps in [[00-course/delivery-and-teaching-method#Student-Support Escalation|Student-Support Escalation]]. For live M12 operations, cadre may record assistance using the five practical levels below.

| M12 practical level | Course support relationship | Description |
|---|---|---|
| Level 1 | Clarify objective/scope | Clarify rules, scope, evidence, deliverable, stop condition, or what the student is trying to accomplish |
| Level 2 | Diagnostic questions | Ask the student to explain evidence, hypothesis, tool output, access context, or next decision |
| Level 3 | Method family or prior module | Point to a relevant Phase 1 module, concept, or method family without naming the specific answer |
| Level 4 | Specific host/service/check area | Direct attention to a bounded area such as a role, service class, account context, relationship type, or host artifact |
| Level 5 | Command-level recovery / demonstration / full solution | Provide command-level recovery, demonstrate the blocked step, or provide a full solution only when needed for safety, learning, infrastructure recovery, or exercise continuity; record material assistance |

## General Rules

- Use the least-direct hint that can restore productive learning.
- Ask for the student's current evidence before giving technical direction.
- Do not give a stronger hint because a student is uncomfortable with uncertainty.
- Escalate faster for setup, range, or tool-version failures.
- Escalate faster when the blocker prevents assessment of the broader Phase 1 skill chain.
- Record Level 4 and Level 5 assistance by default.
- Record lower-level assistance when it materially changes progress.

## Stage-Based Hint Examples

| Stage | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 trigger |
|---|---|---|---|---|---|
| Discovery | Restate LAB-04 only | “Which interface and subnet evidence do you have?” | M03 discovery workflow | Check the approved host-only interface and target-boundary evidence | Wrong adapter or broken lab state persists after diagnostics |
| Initial access | Restate no-credential start | “What authentication or name-resolution evidence exists?” | M06 initial attack-vector family | Look again at name-resolution/authentication-material behavior | Capture/trigger tooling fails due to infrastructure or syntax issue |
| Credential validation | Restate access-level proof requirement | “What does valid authentication prove here?” | M07/M08 identity and access context | Compare SMB/LDAP/WinRM access level by host role | Student cannot progress due to tool syntax after correct reasoning |
| AD enumeration | Restate path reasoning goal | “Which users, groups, computers, and relationships matter?” | M07 AD enumeration model | Ensure relationship/ACL collection is included where relevant | Collection tool failure blocks all downstream assessment |
| Path selection | Restate evidence-driven decisions | “Which path is supported and which is a false lead?” | M08/M09 attack-path reasoning | Compare workstation roles or task/service context | Student has correct access but misses one critical host area after long block |
| Final proof | Restate minimum sufficient proof | “What is the highest access and what proves it?” | M09 domain proof model | Verify group/rights/access-refresh evidence | Strong hint/full solution only near closeout or after infrastructure issue |
| Reporting | Restate report template | “Which evidence best proves the result?” | M00/M09 evidence handling | Use the highest-proof and blocker sections | Student cannot complete report due to formatting, not content |

## Escalation Timing Guidance

- Do not allow more than 30–45 minutes of setup/interface confusion.
- Do not allow more than 60 minutes on a single non-productive path without a diagnostic intervention.
- After each NLT milestone, compare evidence to [[milestone-matrix|Milestone Matrix]] and choose the lowest support level likely to recover progress.
- Use Level 5 only when continued independence no longer serves learning, safety, fairness, or assessment.

## Recording Format

```text
Time:
Student:
Stage:
Hint level:
Student evidence before hint:
Hint or assistance provided:
Material impact on progress: Yes/No
Instructor:
```
