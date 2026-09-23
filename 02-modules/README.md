---
id: DOC-030
title: Modules
type: module-index
status: validated
version: "1.0.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: []
---
# Modules

The module is the primary curriculum unit for CODEC Advanced. Course-day allocation and delivery order are controlled by the Program of Instruction (POI); individual module folders own the instructional content, student notes, instructor guidance, lab integration, checks, references, and presentation source.

## Authoritative Structure

Each module directory follows this standard layout:

```text
MXX-module-slug/
├── 00-module-overview.md
├── 01-instructor-guide.md
├── 02-student-notes.md
├── 03-lab-integration.md
├── 04-instructor-checks.md
├── 05-references.md
└── 06-presentation/
    ├── README.md
    ├── presentation.yaml
    ├── slides.md
    └── speaker-notes.md
```

The module overview is the module-level source of truth for scope, prerequisites, objectives, course-objective mapping, labs, assessment relationship, and validation state. Do not use this index to override module-level metadata.

## Current Catalog

| Module | Capability area | Primary release state | Notes |
|---|---|---|---|
| M00 | Course introduction and operating model | Validated where marked in module files | Establishes course rules, tooling, scope, and delivery expectations. |
| M01 | Information gathering | Validated where marked in module files | Introduces authorized reconnaissance and evidence discipline. |
| M02 | File transfers | Validated where marked in module files | Supports LAB-01 and transfer workflow validation. |
| M03 | Scanning and enumeration | Validated where marked in module files | Supports service discovery and enumeration workflow. |
| M04 | Exploitation basics | Validated where marked in module files | Covers controlled exploitation workflow and source/tool validation boundaries. |
| M05 | Active Directory overview | Validated where marked in module files | Establishes AD concepts, identity, and lab context. |
| M06 | AD initial attack vectors | Validated where marked in module files | Supports early AD access and initial enumeration workflows. |
| M07 | AD post-compromise enumeration | Validated where marked in module files | Supports post-compromise discovery and evidence capture. |
| M08 | AD post-compromise attacks | Validated where marked in module files | Supports controlled AD attack-path execution. |
| M09 | AD domain compromise | Validated where marked in module files | Supports domain-level validation in the approved lab context. |
| M10 | Additional AD attacks | Validated where marked in module files | Adds supporting AD techniques and decision points. |
| M11 | Pivoting and persistence | Validated where marked in module files | Supports controlled pivoting, persistence discussion, and cleanup expectations. |
| M12 | AD full mission profile | Validated where marked in module files | Integrates Phase 1 skills with the final practical model. |
| M13 | Web application enumeration | In review until explicitly promoted | Deferred technical validation stream. |
| M14 | Common web vulnerabilities | In review until explicitly promoted | Deferred technical validation stream and LAB-05 dependency. |

## Validation Rules

- Promote a module file only after its scope, audience boundary, lab dependency, references, and export behavior are confirmed.
- Keep student-facing notes spoiler-safe and aligned to the generic student export allowlist.
- Keep instructor guides, instructor checks, and speaker notes excluded from student export.
- Do not mark M13 or M14 validated solely because this index is validated; their own files control their release state.

## Dataview

```dataview
TABLE phase, capability_area, status, version, labs
FROM "02-modules"
WHERE type = "module-overview"
SORT module ASC
```
