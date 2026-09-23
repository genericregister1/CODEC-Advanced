---
id: DOC-081
title: Student Reporting Guide
type: student-guide
status: validated
version: "1.0.0"
owner: course-owner
audience: [student]
export: include
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: []
---
# Reporting Guide

Reporting turns technical activity into defensible findings. Course reports do not need unnecessary volume; they need clear evidence, accurate interpretation, and scope discipline.

## Minimum Evidence Set

For most module, lab, and scenario tasks, capture:

| Field | Description |
|---|---|
| Activity | Module, lab, scenario event, or assessment task. |
| Target | Approved system, service, file, or artifact. |
| Time | Local date and time of the action or observation. |
| Action | Command, request, workflow step, or manual action. |
| Output | Relevant result, screenshot, log extract, or artifact reference. |
| Interpretation | What the output means and what it does not prove. |
| Cleanup | Reset, shutdown, or handoff status when applicable. |

## Writing Standard

- Be factual and concise.
- Separate evidence from assumptions.
- Explain why the finding matters in the exercise context.
- Avoid unsupported conclusions.
- Redact or omit unnecessary sensitive data.
- Use assigned templates when provided.

## File and Artifact Naming

Use names that are readable, stable, and scoped to the activity. A useful pattern is:

```text
YYYYMMDD_HHMM_<activity>_<target>_<purpose>.<ext>
```

## Common Problems

| Problem | Correction |
|---|---|
| Screenshot without explanation | Add the action taken and interpretation. |
| Command output without target | Record host, service, account, or file context. |
| Claim without evidence | Add output or artifact reference supporting the claim. |
| Excessive secrets in report | Redact or replace with controlled references. |
| Unclear cleanup state | Record reset/shutdown/handoff status. |
