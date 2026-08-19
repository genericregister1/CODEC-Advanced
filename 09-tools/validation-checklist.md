---
id: CHK-REPO-001
title: Repository Scaffold Validation Checklist
type: repository-checklist
status: draft
version: "0.2.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [validation, repository, scenarios]
---
# Repository Scaffold Validation Checklist

## Structure

- [ ] All required top-level directories exist.
- [ ] Module directories M00–M14 exist.
- [ ] Every module contains six standard documents and `06-presentation`.
- [ ] Lab directories LAB-01–LAB-05 exist.
- [ ] Every SXX scenario package contains the required Option-3 package control, architecture, student-release, cadre, range-contract, and assessment paths.

## Metadata

- [ ] Maintained Markdown files contain required YAML fields.
- [ ] Document, module, lab, presentation, and scenario identifiers are unique.
- [ ] Status, audience, export, and phase values use controlled vocabularies.
- [ ] Scenario student artifacts use `export: generated`; scenario content never uses the generic `export: include` path.

## Presentations

- [ ] Every module contains `slides.md`, `presentation.yaml`, and `speaker-notes.md`.
- [ ] Slide identifiers are unique within each deck.
- [ ] App-import and standalone profiles build successfully.

## Baseline Student Export

- [ ] Export uses an allowlist and fails closed.
- [ ] `05-scenarios` is excluded from the generic student export.
- [ ] Cadre-only notes and scenario control are absent.
- [ ] Lab content follows `lab-export-manifest.yaml`.
- [ ] Generated package records source version and build date.

## Scenario Student Release

- [ ] Selected SXX release manifest contains only approved, enabled artifacts.
- [ ] Every release source is student/shared, `export: generated`, and tagged with the correct scenario ID.
- [ ] Syndicate scope and any per-syndicate source mapping are correct.
- [ ] Triggered/scheduled/on-request conditions are documented for cadre even though the generator does not evaluate the real-world condition.
- [ ] Generated scenario bundle contains no cadre links, excluded content, other-scenario material, deployment secrets, or unintended future inject material.
- [ ] Scenario package build identifier is recorded in the cohort POI.

## Range Contract / Phase 2 Readiness

- [ ] Selected scenario version declares the intended range contract ID/version.
- [ ] External range implementation release declares the same contract version.
- [ ] All mandatory contract requirements have validation results.
- [ ] Enterprise-instance isolation and shared-service side-effect controls have been tested.
- [ ] Day 9 scenario-access suspension and state-preservation/resume behavior have been rehearsed for S01.
- [ ] Contract validation record is referenced in the cohort POI.

## Operational Review

- [ ] Course objectives are approved.
- [ ] POI is populated for the cohort.
- [ ] Labs are validated against delivered images.
- [ ] M04 public exploit source and tool commands are revalidated.
- [ ] Selected Phase 2 scenario, contract, range implementation, student-release package, staffing, and supporting elements pass go/no-go.
