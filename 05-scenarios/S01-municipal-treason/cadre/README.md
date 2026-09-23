---
id: S01-DOC-030
title: S01 Cadre Control
type: scenario-cadre-control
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
tags: [S01, cadre-control]
scenario: S01
---

# S01 Cadre Control

This directory owns spoiler-bearing S01 control material: master scenario state, delivery logic, attack paths, injects, supported-element coordination, exercise-control roles, interventions, and closeout control.

## Pass 1 design dependencies

Cadre control must conform to the authoritative Pass 1 architecture:

- [[05-scenarios/S01-municipal-treason/architecture/README|S01 Architecture Control]]
- [[05-scenarios/S01-municipal-treason/range-contract/README|S01 Range Contract]]
- cadre logical diagrams under `05-scenarios/S01-municipal-treason/assets/cadre/`

Pass 2 must not redesign these boundaries merely to simplify an attack path.

## Runtime principles

- Enterprise design and intended attack paths are authored once and instantiated for A/B/C.
- Runtime progress is syndicate-scoped by default.
- Cross-syndicate effects are prohibited unless explicitly declared.
- Day 9 freezes scenario progression and student S01 access; preserved state resumes on Day 10.
- Wi-Fi access is obtained through the team credential recovered from the assigned VPS/CMS, not required handshake cracking.
- `RPI-ROZ-CTRL` is a non-domain controlled pivot and must not expose the later Windows scoped-name-resolution condition.
- Day-15 convergence gives the combined team access to the separate final-objective LAN while A/B/C municipal AD remains isolated.
- Cadre intervention supports safety, continuity, learning, and scenario control without converting S01 into a fixed walkthrough.

## Control areas

- [[05-scenarios/S01-municipal-treason/cadre/attack-paths/README|Attack Paths]]
- [[05-scenarios/S01-municipal-treason/cadre/injects/README|Injects]]
- [[05-scenarios/S01-municipal-treason/cadre/supporting-elements/README|Supported Element and Control Roles]]
- [[05-scenarios/S01-municipal-treason/cadre/interventions/README|Interventions]]

Detailed master-state, daily-control, attack-path, inject and closeout files are Pass 2 work.
