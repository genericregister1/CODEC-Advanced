---
id: EXT-005-OVERVIEW
title: EXT-005 Password Spraying Extension Overview
type: course-extension-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [course-extension, password-spraying, active-directory, authentication, sensitive, overview, cadre]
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
phase_suitability: 
  - phase-1
  - phase-2
  - post-course-reading
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# EXT-005 — Password Spraying Extension Overview

## Purpose

Password spraying planning, policy enumeration, user-list governance, lockout risk management, execution boundaries, and defensive considerations.

## Course Position

EXT-005-password-spraying is an optional course extension. It is not a required module, lab baseline, assessment dependency, or guaranteed live-delivery item. It may be introduced when time, student readiness, lab state, and authorization conditions support it.

There is no presentation package for this extension.

## Student Self-Study Posture

The exported `01-student-quickstart.md` is a standalone student guide, not a thin summary. Students receive it even if the extension is not delivered live so they can study the concept and approved workflow after the course.

## Appropriate Introduction Points

Best fit: Phase 1, Phase 2, post-course reading.

Use the extension when it reinforces approved course objectives, practical assessment workflow, evidence quality, operational discipline, or optional recovery/expansion time. Do not introduce it if it displaces required module or assessment activity.

## Sensitivity and Delivery Boundary

Sensitivity: `sensitive`.

Sensitive delivery controls apply. Cadre must explicitly brief authorization, evidence handling, and stop-work boundaries before any hands-on activity.

Student execution boundary: `lab-only-or-cadre-approved`.

Cadre-controlled components:

- `lockout-risk-management`
- `credential-material-handling`
- `authentication-testing-execution`

## Student and Cadre Content Boundaries

Student-facing material contains the detailed standalone learning guide, approved-use boundary, practical workflow, evidence expectations, troubleshooting, cleanup, and self-study support.

Cadre-only material contains delivery guidance, timing decisions, safety controls, environment preparation, recovery handling, validation requirements, and non-exportable context.

## Stop-Work Conditions

Stop or suspend the extension if:

- the active rules of engagement do not clearly authorize the activity;
- systems, accounts, domains, shares, files, or infrastructure are not in scope;
- students attempt to use real secrets, personal data, customer data, or third-party systems;
- evidence handling requirements are unclear;
- tool behavior creates unexpected operational impact; or
- the extension begins to displace required course outcomes.
