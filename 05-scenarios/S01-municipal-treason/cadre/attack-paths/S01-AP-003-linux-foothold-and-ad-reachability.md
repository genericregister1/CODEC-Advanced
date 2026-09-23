---
id: S01-DOC-108
title: S01-AP-003 — Linux Foothold and Controlled AD Reachability
type: scenario-attack-path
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
tags: [S01, attack-paths, pass2]
scenario: S01
---

# S01-AP-003 — Linux Foothold and Controlled AD Reachability

## Control summary

The unsafe radio-maintenance panel reveals predefined radio-maintenance actions and Pi access material, allowing students to establish `RPI-ROZ-CTRL` as the controlled internal pivot.

## Starting condition

S01-ST-040 reached through the radio application.

## Student-visible observations

Advanced maintenance page, actions to connect/control the Pi, enable access, and obtain Pi access material.

## Cadre-only truth

`RPI-ROZ-CTRL` is non-domain Linux. It provides controlled routed/proxied reachability to own-syndicate AD services but cannot observe the later LLMNR condition.

## Intended state transition

S01-ST-040 → S01-ST-050.

## Evidence and reporting hooks

Evidence of privileged SSH access to `RPI-ROZ-CTRL`, route/pivot understanding, and own-syndicate AD service reachability.

## Gates and negative controls

No L2 bridging, no Wi-Fi-to-AD shortcut, no cross-syndicate reachability, no premature LLMNR/NBNS or mitm6-style shortcut.

## Intervention notes

This is an essential path. Technical failure may justify Level-4 recovery or Level-5 controlled fail-forward to preserve scenario continuity.
