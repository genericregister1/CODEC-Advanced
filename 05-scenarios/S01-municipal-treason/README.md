---
id: S01-DOC-001
title: S01 Scenario Package Control
type: scenario-package-control
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [S01, phase-2, scenario-control]
scenario: S01
---

# S01 Scenario Package Control

S01 is the first-run CODEC Advanced Phase 2 scenario. Its final scenario title and detailed enterprise design are pending structured import from the dedicated scenario/AD and cyber-range design workstreams.

## Current Approved Framework Decisions

- Supported schedule: nine-day Days 8–16 Phase 2 reference window.
- Scenario operating days: Day 8 and Days 10–16.
- Day 9: M13/M14 in LAB-05; student S01 access suspended; S01 state preserved; no scenario-trigger progression.
- Syndicates: exactly three for S01 v1.
- Enterprise model: one canonical logical design instantiated three times on one range.
- Domains: `pliesovce-a.reb`, `pliesovce-b.reb`, `pliesovce-c.reb`.
- Enterprise isolation: required between A/B/C instances.
- Shared services: simulated Internet, DNS, and other explicitly designed common services may be shared.
- Shared-state default: no cross-syndicate side effects unless deliberately defined by S01.
- Attack paths/inject logic: authored once; runtime state syndicate-scoped by default.
- Student distribution: separate generated S01 packages/bundles; never part of the generic course student export.
- Exercise-design authority: this S01 package once populated and reviewed.
- Deployment authority: separate cyber-range implementation repository.

## Package Navigation

- [[00-scenario-overview|Scenario Overview]]
- [[05-scenarios/S01-municipal-treason/architecture/README|Architecture]]
- [[05-scenarios/S01-municipal-treason/student/README|Student Release Control]]
- [[05-scenarios/S01-municipal-treason/cadre/README|Cadre Control]]
- [[05-scenarios/S01-municipal-treason/range-contract/README|Range Contract]]
- [[05-scenarios/S01-municipal-treason/assessment/README|Scenario Assessment Mapping]]

Machine-readable control files:

- `scenario.yaml`
- `student/release-manifest.yaml`
- `range-contract/range-contract.yaml`
