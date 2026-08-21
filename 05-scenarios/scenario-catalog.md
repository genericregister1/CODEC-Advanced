---
id: DOC-062
title: Scenario Catalog
type: scenario-catalog
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [phase-2, scenario-catalog]
---

# Scenario Catalog

| ID  | Scenario                                                               | Supported reference window       | Operational days  | Syndicates | Range contract         | Status | Scenario version |
| --- | ---------------------------------------------------------------------- | -------------------------------- | ----------------- | ---------: | ---------------------- | ------ | ---------------- |
| S01 | [[05-scenarios/S01-municipal-treason/README\|S01 — Municipal Treason]] | Days 8–16 (9-day Phase 2 window) | Day 8, Days 10–16 |          3 | `S01-RANGE-001` v0.9.0 | in-review | 0.9.0            |

## Catalog Rules

- A new scenario receives a new stable `SXX` identifier and is a course minor-version-level change under current release governance.
- Compatible revisions remain under the same SXX package and use the scenario package version lifecycle.
- Range-contract versions and external range-implementation versions are independent of scenario versions.
- The cohort operating POI records the selected SXX, scenario version, range contract/version, external range implementation release, and approved validation record.
- Only one scenario is selected for a normal cohort unless TCOD explicitly approves a different delivery model.
