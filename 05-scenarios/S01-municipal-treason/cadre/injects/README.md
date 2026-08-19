---
id: S01-DOC-032
title: S01 Inject Control
type: scenario-inject-index
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [S01, injects, triggers]
scenario: S01
---

# S01 Inject Control

Use IDs `S01-INJ-NNN`.

Prefer condition-driven triggers over fixed wall-clock delivery. Each inject records its trigger, eligible window if applicable, scope, owner, expected effect, release artifact(s), and fallback/intervention logic.

Default scope is the affected syndicate. `global` or multi-syndicate scope must be explicit.
