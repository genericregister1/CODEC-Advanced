---
id: EXT-005-CADRE
title: EXT-005 Password Spraying Cadre Guide
type: course-extension-cadre-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [course-extension, password-spraying, active-directory, authentication, sensitive, cadre-only]
extension: EXT-005-password-spraying
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: sensitive
student_execution_boundary: lab-only-or-cadre-approved
cadre_controlled_components: 
  - lockout-risk-management
  - credential-material-handling
  - authentication-testing-execution
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# EXT-005 — Password Spraying Cadre Guide

> [!danger] Cadre-only
> This guide supports instructor delivery, environment preparation, validation, recovery, and export-boundary review. Do not export it to students. The student quickstart is intentionally detailed and should be treated as the baseline reading for both students and cadre.

## Delivery Intent

Use this extension to support optional learning without turning optional material into an assessment requirement. The student quickstart is a standalone guide; the cadre guide is the delivery-control delta.

Primary use: Authorized password spraying preparation and lab-safe execution discipline.

## Delivery Modes

| Mode | Recommended use |
|---|---|
| Discussion and self-study support | Safe default when live time is limited |
| Guided hands-on practice | Use only with approved lab values and evidence expectations |
| Instructor-controlled demonstration | Use only after explicit boundary briefing and readiness validation |

## When to Use

Use this extension when:

- it supports an active course objective, lab condition, recovery need, or approved enrichment path;
- students have the prerequisite context to understand the boundary and evidence implications;
- required course content will not be displaced;
- the environment and accounts are known and authorized; and
- the cadre can validate setup, supervise execution where needed, and confirm cleanup.

## When Not to Use

Do not introduce this extension when:

- the cohort is behind on required module work;
- the rules of engagement do not explicitly permit the activity;
- the target systems, accounts, data, domains, shares, or tools are ambiguous;
- students may interpret the extension as permission for unsupervised external use;
- evidence storage or sanitization has not been defined; or
- monitoring, operational-impact, or cleanup requirements cannot be met.

## Student Export Boundary

Student export includes `01-student-quickstart.md` and any future files under `assets/approved-student-assets/`. Cadre guide, validation checklist, scripts, unapproved assets, solution notes, internal setup decisions, and instructor-only recovery notes remain excluded.

The student guide should remain detailed enough for self-study even when the extension is not delivered live. Do not reduce it to a summary merely because the extension is optional.

## Cadre-Controlled Components

- `lockout-risk-management`
- `credential-material-handling`
- `authentication-testing-execution`

## Delivery Checklist

1. Confirm authorization and scope.
2. Confirm student prerequisite knowledge.
3. Prepare lab-only or approved values.
4. Prepare evidence folder expectations.
5. Brief stop-work conditions.
6. Deliver discussion or hands-on practice according to the selected mode.
7. Validate student outputs only against approved objectives.
8. Confirm cleanup and final-state restoration.

## Recovery Guidance

If tool behavior, output volume, account impact, network pathing, or evidence sensitivity deviates from the approved plan, stop the activity, preserve only required logs, reset affected lab systems where needed, and document the deviation for course review.
