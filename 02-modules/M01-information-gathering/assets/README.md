---
id: M01-ASSET-INDEX
title: M01 Assets
type: module-asset-index
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-11
tags: [m01, assets, screenshots, demonstrations, exercise-files, review-required]
module: M01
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

They remain review-controlled assets for the `1.0.0` release gate. Instructors may use them during M01 as curated teaching visuals, but should keep the discussion inside the authorized red-team training context and avoid turning visual examples into operational steps against the depicted real-world subjects.

> [!warning] Manual review before `1.0.0`
> Confirm every screenshot remains sanitized for faces, names, badges, addresses, facility details, personal data, credentials, breach records, and other sensitive details before final release.

## Authority Boundaries

- `00-module-overview.md` owns module purpose, scope, objectives, exclusions, and completion evidence.
- `01-instructor-guide.md` owns delivery flow, demonstration control, screenshot facilitation, and high-risk topic handling.
- `02-student-notes.md` owns student-facing concepts, screenshot examples, and the DNS evidence activity.
- `03-lab-integration.md` owns approved public-resource use.
- `04-instructor-checks.md` owns observation criteria.
- `05-references.md` owns the reference register.
- This directory owns only supporting assets and asset-handling metadata.

## Integration Checklist

- [x] Preserve sanitized renamed source screenshots for M01 in-review delivery.
- [x] Reference the screenshots from `02-student-notes.md` as real-world examples.
- [x] Add instructor facilitation guidance for screenshots in `01-instructor-guide.md`.
- [ ] Reconfirm screenshot sanitization before `1.0.0` release.
- [ ] Confirm whether any screenshots should also be embedded in the reveal.js presentation.
- [ ] Do not include raw PDF files in the repository.
- [ ] Run repository validation after any asset or metadata change.
