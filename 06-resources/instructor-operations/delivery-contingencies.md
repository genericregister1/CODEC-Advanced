---
id: DOC-077
title: Delivery Contingencies
type: instructor-runbook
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
tags: []
---
# Delivery Contingencies

Contingencies preserve instructional value when the planned activity cannot run as designed. They must not bypass authorization, leak hidden content, or create untracked changes to lab or scenario state.

## Lab Outage

Use the least disruptive substitute that still supports the objective:

1. Re-run from a known-good snapshot if available.
2. Use prepared screenshots, sanitized command output, or packet captures.
3. Convert the activity into a decision exercise or evidence-review exercise.
4. Move to another prerequisite-compatible module only if the POI can be updated cleanly.

Never substitute public targets or unapproved systems.

## Presentation or Tooling Issue

- Use the Markdown source if the generated deck is unavailable.
- Use app-import output or standalone output depending on what is available.
- Record toolchain or build issues for repository review.

## Schedule Drift

When time is lost:

- preserve prerequisite order;
- update the POI or daily plan;
- explicitly communicate what is skipped, compressed, or deferred;
- avoid rushing through safety or evidence expectations;
- record the change in delivery notes.

## Scenario Delivery Issue

For Phase 2 scenarios, hold release of additional student material until scenario-control confirms the new state. If the range cannot support the planned path, document the issue and use only approved contingency injects or discussion-based activities.

## Go / No-Go

A contingency is acceptable only when it preserves safety, scope, disclosure control, and instructional alignment. Otherwise pause the activity and escalate.
