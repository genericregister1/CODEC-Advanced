---
id: S01-DOC-127
title: S01-INJ-006 — Pi Pivot Recovery Cue
type: scenario-inject
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, injects, pass2]
scenario: S01
---

# S01-INJ-006 — Pi Pivot Recovery Cue

## Control summary

| Field | Value |
|---|---|
| Release mode | on-request Day 11 |
| Scope | syndicate |
| Owner | Range master / syndicate cadre |

## Purpose

Recover or clarify `RPI-ROZ-CTRL` access when range state or excessive ambiguity blocks the essential pivot.

## Student-facing content boundary

Final wording is produced in a later student-release pass. This control file fixes the approved intent and prevents release of hidden path details before the trigger.

## Evidence/control note

Record release time, affected syndicate or combined-team scope, reason for release, and expected next state.

## 27 November 2026 implementation reconciliation

Actual controller is the non-domain i-OTO Pi v0.3.0. Its SSH/controller health was operator-confirmed, but the student's intended access-material handoff from the Windows UI is not independently rehearsed. If recovery is needed use approved infrastructure controls without credential disclosure or fictitious panel behavior; maintain Case A/B and per-team isolation.
