---
id: CHK-REPO-001
title: Repository Scaffold Validation Checklist
type: repository-checklist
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
tags: [validation, repository, scenarios]
---
# Repository Validation Checklist

Use this checklist when preparing a release candidate, reviewing major content changes, or validating a delivery branch.

## Structure

| Check | Complete | Notes |
|---|---|---|
| All required top-level directories exist. | [ ] | |
| Module directories M00–M14 exist. | [ ] | |
| Every module contains standard documents and `06-presentation`. | [ ] | |
| Lab directories LAB-01–LAB-05 exist. | [ ] | |
| Scenario packages contain required package-control, architecture, student-release, cadre, range-contract, and assessment paths. | [ ] | |

## Metadata

| Check | Complete | Notes |
|---|---|---|
| Maintained Markdown files contain required YAML fields. | [ ] | |
| Document, module, lab, presentation, and scenario identifiers are unique. | [ ] | |
| Status, audience, export, and other controlled values use approved vocabulary. | [ ] | |
| Lifecycle status and version values are aligned. | [ ] | |
| Scenario student artifacts use `export: generated` and are excluded from generic student export. | [ ] | |

## Presentations

| Check | Complete | Notes |
|---|---|---|
| Every module contains `slides.md`, `presentation.yaml`, and `speaker-notes.md`. | [ ] | |
| Presentation validation passes. | [ ] | |
| App-import build succeeds. | [ ] | |
| Standalone builds succeed when npm dependencies are installed. | [ ] | |

## Baseline Student Export

| Check | Complete | Notes |
|---|---|---|
| Export uses an allowlist and fails closed. | [ ] | |
| `05-scenarios` is excluded from the generic student export. | [ ] | |
| Cadre-only notes and scenario-control material are absent. | [ ] | |
| Lab content follows `lab-export-manifest.yaml`. | [ ] | |
| Generated package records source version and build date. | [ ] | |

## Scenario Student Release

| Check | Complete | Notes |
|---|---|---|
| Selected scenario release manifest contains only approved, enabled artifacts. | [ ] | |
| Every release source is student/shared, `export: generated`, and tagged with the correct scenario ID. | [ ] | |
| Syndicate scope and any per-syndicate source mapping are correct. | [ ] | |
| Triggered, scheduled, and on-request conditions are documented for cadre. | [ ] | |
| Generated scenario bundle contains no cadre links, excluded content, other-scenario material, deployment secrets, or unintended future inject material. | [ ] | |
| Scenario package build identifier is recorded in the cohort POI. | [ ] | |

## Range Contract / Phase 2 Readiness

| Check | Complete | Notes |
|---|---|---|
| Selected scenario version declares the intended range contract ID and version. | [ ] | |
| External range implementation declares the same contract version. | [ ] | |
| Mandatory contract requirements have validation results. | [ ] | |
| Isolation and shared-service side-effect controls have been tested. | [ ] | |
| Pause, resume, and state-preservation behavior has been rehearsed where applicable. | [ ] | |
| Contract validation record is referenced in the cohort POI. | [ ] | |

## Operational Review

| Check | Complete | Notes |
|---|---|---|
| Course objectives are approved. | [ ] | |
| POI is populated for the cohort. | [ ] | |
| Labs are validated against delivered images. | [ ] | |
| Version-sensitive exploit/tool demonstrations are revalidated. | [ ] | |
| Selected Phase 2 scenario, range implementation, student-release package, staffing, and supporting elements pass go/no-go. | [ ] | |
