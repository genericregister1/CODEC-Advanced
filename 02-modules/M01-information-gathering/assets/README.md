---
id: M01-ASSET-INDEX
title: M01 Assets
type: module-asset-index
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m01, assets, screenshots, demonstrations, exercise-files, review-required]
module: M01
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M01 Assets

This directory contains supporting material for **M01 — Information Gathering**. It supplements the canonical module files and does not replace their authority.

## Directory Model

| Directory | Purpose | Default audience | Standing student export |
|---|---|---|---|
| `demonstrations/` | Instructor-controlled demonstration notes or prepared outputs | Cadre | Exclude |
| `exercise-files/` | Reserved for student-safe support files if later approved | Defined per file | Include only after explicit approval |
| `source-screenshots/` | Sanitized and renamed real-world example screenshots used by student notes and instructor facilitation | Student-facing examples with cadre facilitation | Include for `0.9.0 in-review`; manual review before `1.0.0` |
| `../06-presentation/assets/` | Reveal.js presentation-only media | Presentation package | Controlled by presentation build |

## Handling Rule

The screenshots were provided as legal, authorized open-source material and have been sanitized and renamed as `M01-img001.png` through `M01-img028.png`. They are currently referenced from `02-student-notes.md` as real-world examples for physical OSINT, social OSINT, email discovery, and breach-data awareness.

## Authority Boundaries

- `00-module-overview.md` owns module purpose, scope, objectives, exclusions, and completion evidence.
- `01-instructor-guide.md` owns delivery flow, demonstration control, screenshot facilitation, and high-risk topic handling.
- `02-student-notes.md` owns student-facing concepts, screenshot examples, and the DNS evidence activity.
- `03-lab-integration.md` owns approved public-resource use.
- `04-instructor-checks.md` owns observation criteria.
- `05-references.md` owns the reference register.
- This directory owns only supporting assets and asset-handling metadata.

