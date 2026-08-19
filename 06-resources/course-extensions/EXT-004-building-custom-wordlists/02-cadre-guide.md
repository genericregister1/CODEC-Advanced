---
id: EXT-004-CADRE
title: EXT-004 Building Custom Wordlists Cadre Guide
type: course-extension-cadre-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [course-extension, wordlists, osint, enumeration, authorized-assessment, cadre-only]
extension: EXT-004-building-custom-wordlists
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: 
  - breach-data-processing
  - authentication-attack-workflows
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# EXT-004 — Building Custom Wordlists Cadre Guide

> [!danger] Cadre-only
> This guide supports instructor delivery, environment preparation, validation, recovery, and export-boundary review. Do not export it to students. The student quickstart is intentionally detailed and should be treated as the baseline reading for both students and cadre.

## Delivery Intent

Use this extension to support optional learning without turning optional material into an assessment requirement. The student quickstart is a standalone guide; the cadre guide is the delivery-control delta.

Primary use: Custom wordlist construction and evidence-quality methodology.

## Delivery Modes

| Mode | Recommended use |
|---|---|
| Discussion and self-study support | Safe default when live time is limited |
| Guided hands-on practice | Use only with approved lab values and evidence expectations |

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

- `breach-data-processing`
- `authentication-attack-workflows`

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

## Source Instructor Notes

This course extension is designed to teach wordlist construction methodology safely. It should not be expanded into live password spraying, credential stuffing, online login testing, account lockout avoidance, MFA bypass, or breach-data processing. Keep practical examples generic, synthetic, and benign.

Recommended course handling:

- use football-themed or fictional datasets;
- require students to document sources and transformations;
- grade students on methodology and evidence quality;
- avoid grading students on attack success;
- keep sensitive topics conceptual unless a separate approved lab governs them.
