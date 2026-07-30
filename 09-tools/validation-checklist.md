---
id: CHK-REPO-001
title: Repository Scaffold Validation Checklist
type: repository-checklist
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
---
# Repository Scaffold Validation Checklist

## Structure

- [ ] All required top-level directories exist.
- [ ] Module directories M00–M14 exist.
- [ ] Every module contains six standard documents and `06-presentation`.
- [ ] Lab directories LAB-01–LAB-04 exist.

## Metadata

- [ ] Maintained Markdown files contain required YAML fields.
- [ ] Document, module, lab, and presentation identifiers are unique.
- [ ] Status, audience, export, and phase values use controlled vocabularies.

## Presentations

- [ ] Every module contains `slides.md`, `presentation.yaml`, and `speaker-notes.md`.
- [ ] Slide identifiers are unique within each deck.
- [ ] App-import and standalone profiles build successfully.

## Student Export

- [ ] Export uses an allowlist and fails closed.
- [ ] Cadre-only notes and scenario control are absent.
- [ ] Lab content follows `lab-export-manifest.yaml`.
- [ ] Generated package records source version and build date.

## Operational Review

- [ ] Course objectives are approved.
- [ ] POI is populated for the cohort.
- [ ] Labs are validated against delivered images.
- [ ] M04 public exploit source and tool commands are revalidated.
