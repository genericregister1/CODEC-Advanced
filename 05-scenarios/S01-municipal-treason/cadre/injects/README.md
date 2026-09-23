---
id: S01-DOC-120
title: S01 Inject Control
type: scenario-inject-index
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: [S01, injects, triggers]
scenario: S01
---

# S01 Inject Control

Use IDs `S01-INJ-NNN`. Prefer condition-driven triggers over fixed wall-clock delivery.

## Inject index

| Inject | Purpose | Scope | Default release mode |
|---|---|---|---|
| S01-INJ-001 | Mission order | global/student-safe | scheduled |
| S01-INJ-002 | Day-8 operational start | syndicate | scheduled |
| S01-INJ-003 | Day-9 pause notice | global | scheduled |
| S01-INJ-004 | Day-10 web return | syndicate | scheduled/condition |
| S01-INJ-005 | Wi-Fi/radio transition cue | syndicate | triggered/on-request |
| S01-INJ-006 | Pi pivot recovery cue | syndicate | on-request/cadre-discretionary |
| S01-INJ-007 | Archive correlation cue | syndicate | on-request/condition |
| S01-INJ-008 | Windows-side event arming | syndicate/range-control | triggered |
| S01-INJ-009 | Mayor evidence context | syndicate | triggered |
| S01-INJ-010 | Domain validation authorization | syndicate | triggered/cadre-approval |
| S01-INJ-011 | Day-15 convergence tasking | combined-team | cadre-controlled |
| S01-INJ-012 | Final closeout tasking | combined-team | scheduled |

Inject wording and student release artifacts remain subject to Pass 3 polishing. This pass fixes intent, triggers, authorities, and boundaries.
