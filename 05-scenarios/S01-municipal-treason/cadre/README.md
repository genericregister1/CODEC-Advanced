---
id: S01-DOC-030
title: S01 Cadre Control
type: scenario-cadre-control
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [S01, cadre-control]
scenario: S01
---

# S01 Cadre Control

This directory owns spoiler-bearing S01 control material: master scenario state, delivery logic, attack paths, injects, supporting-element behavior, interventions, and closeout control.

## Runtime Principles

- The enterprise design and intended attack paths are authored once and instantiated for Syndicates A/B/C.
- Runtime progress is tracked per syndicate by default.
- An event affecting one syndicate must not affect another unless the scenario explicitly declares a broader scope.
- Day 9 freezes scenario progression and student range access; preserved state resumes on Day 10.
- Cadre intervention supports safety, continuity, learning, and scenario control without converting S01 into a fixed walkthrough.

## Control Areas

- [[05-scenarios/S01-municipal-treason/cadre/attack-paths/README|Attack Paths]]
- [[05-scenarios/S01-municipal-treason/cadre/injects/README|Injects]]
- [[05-scenarios/S01-municipal-treason/cadre/supporting-elements/README|Supporting Elements]]
- [[05-scenarios/S01-municipal-treason/cadre/interventions/README|Interventions]]

Detailed storyline, master-state, daily-control, and closeout files will be added after the scenario-design extract is incorporated.
