---
id: S01-DOC-214
title: S01 Scenario Rehearsal Checklist
type: scenario-rehearsal-checklist
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-08-21
tags:
- S01
- review
- rehearsal
- validation
scenario: S01
---

# S01 Scenario Rehearsal Checklist

A full end-to-end rehearsal is required before S01 progresses to `0.9.0 in-review` and again before `1.0.0 validated`, unless TCOD explicitly approves a narrower rehearsal with documented risk.

## Rehearsal phases

| Phase | Required before 0.9.0 | Required before 1.0.0 | Notes |
|---|---:|---:|---|
| Student export/package test | yes | yes | Test A/B/C and all release modes. |
| Baseline/scenario-start disclosure test | yes | yes | Confirm no early leaks. |
| Day-8 public/RF observation test | yes | yes | Can be functional or tabletop where RF is not final. |
| Day-9 pause/resume test | yes | yes | Must be technical, not tabletop only. |
| Day-10 VPS/CMS artifact recovery test | yes | yes | Confirm required artifacts. |
| Wi-Fi credential test | yes | yes | Confirm A/B/C separation. |
| Radio/Pi transition test | yes | yes | Confirm Etela/radio path and Pi access. |
| Controlled AD pivot test | yes | yes | Confirm allowed and blocked traffic. |
| Day-13 Windows-side event test | yes | yes | Confirm not visible from Pi. |
| Archive evidence discovery test | yes | yes | Confirm corpus placement and evidence tiers. |
| Delegated service/domain-validation path test | yes | yes | Confirm protected marker reachability. |
| Day-15 final-objective gate test | yes | yes | May be tabletop for supported-element coordination if final environment exists separately. |
| Final-objective supported-element coordination | tabletop allowed | technical preferred | User-approved as tabletop-capable where needed. |
| Reporting/closeout test | yes | yes | Confirm Day-16 timebox is protected. |

## Rehearsal record

Record:

- date;
- range implementation version;
- scenario version;
- range-contract version;
- tester/cadre participants;
- pass/fail per phase;
- defects and mitigation;
- go/no-go decision.
