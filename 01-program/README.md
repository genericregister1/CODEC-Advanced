---
id: DOC-020
title: CODEC Advanced Program Home
type: program-home
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-07-31
tags: [program, scheduling, traceability, governance]
phase: course-wide
---

# CODEC Advanced Program Home

This directory is the authoritative program-architecture and scheduling layer for **CODEC Advanced** (`COD-ADV-SVK-01`). It converts the approved course definition in [[00-course/README|00-course]] into a sequenced, traceable, and adaptable delivery model without duplicating module, lab, assessment, or scenario content.

> [!important] Authority boundary
> The files in this directory define the reusable program baseline. The active cohort [[01-program/program-of-instruction|Program of Instruction]] is created on a delivery branch and becomes the authority for calendar dates, instructors, execution blocks, approved adaptations, and revision history for that cohort.

## Baseline Status

| Field | Current value |
|---|---|
| Program baseline | `0.9.0` |
| Status | In review |
| Course baseline dependency | `00-course` version `0.9.0` |
| Reference delivery | 18 scheduled instructional days |
| Phase 1 instruction and practice | 9 days for M00–M11 |
| Phase 1 final practical | 1 full day for M12 |
| Reference Phase 2 duration | 8 days |
| Approved Phase 2 range | 7–9 days |
| Active schedule authority | Cohort POI on the delivery branch |
| Module-objective traceability | Program-level mapping complete; detailed module learning objectives pending module development |
| M13/M14 environment | `TBD`; release blocker before `1.0.0` |

## Program Documents

| Document                                                              | Purpose                                                                                                              | Audience / export             |
| --------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| [[01-program/program-overview\|Program Overview]]                     | Student-safe explanation of course progression, daily rhythm, and Phase 2 operating model                            | Cadre and students; included  |
| [[01-program/module-catalog\|Module Catalog]]                         | Approved module architecture, planning durations, objective ownership, lab relationship, and current source maturity | Cadre and students; included  |
| [[01-program/module-sequence\|Module Sequence]]                       | Prerequisites, progression, adaptation boundaries, and the Phase 2 instructional pause                               | Cadre and students; included  |
| [[01-program/course-traceability-matrix\|Course Traceability Matrix]] | Mapping from course objectives to modules, activities, environments, observations, evidence, and deliverables        | Cadre; excluded               |
| [[01-program/program-of-instruction\|Program of Instruction]]         | Fully populated relative-day reference POI and cohort activation control                                             | Cadre; generated for delivery |
| [[01-program/schedule-variants\|Schedule Variants]]                   | Approved seven-, eight-, and nine-day Phase 2 patterns and contingency rules                                         | Cadre; excluded               |

## Program Control Principles

1. Module identifiers, names, paths, objectives, and source content remain stable when delivery dates or block order change.
2. The POI owns course-day and execution-block assignments. Module files do not own calendar placement.
3. Prerequisites must remain satisfied when the chief instructor adapts sequence or duration.
4. M10 is required. Its mandatory core implements CO-11; only separately identified enrichment may be reduced or omitted.
5. M12 remains a one-day individual practical in LAB-04 and must precede Phase 2.
6. M13 and M14 are mandatory and occur during the Phase 2 delivery window. Scenario operations pause for their instruction and practice, then resume.
7. Phase 2 uses cadre-assigned syndicates balanced for technical capability, language support, experience, and working dynamics.
8. Material cohort changes are recorded in the active POI revision log; permanent baseline changes require TCOD approval.

## Authoritative Dependencies

| Requirement                                                     | Authority                                                            |
| --------------------------------------------------------------- | -------------------------------------------------------------------- |
| Course aim, objectives, policy, completion, and teaching method | [[00-course/README\|00-course]]                                      |
| Instructional content and module learning objectives            | [[02-modules/README\|02-modules]]                                    |
| Lab setup, isolation, validation, reset, and troubleshooting    | [[03-labs/README\|03-labs]]                                          |
| Evidence and practical observation artifacts                    | [[04-assessments/README\|04-assessments]]                            |
| Phase 2 scenario content and control                            | [[05-scenarios/README\|05-scenarios]]                                |
| Daily delivery operations and contingencies                     | [[06-resources/instructor-operations/README\|Instructor Operations]] |
| Release approval and support lifecycle                          | [[00-course/release-information\|Release Information]]               |

## Implementation Dependencies Before 1.0.0

- Develop and approve module learning objectives for M00–M14, then replace program-level traceability placeholders with final `MXX-LO-XX` identifiers.
- Provide and validate the authoritative technical environment for M13 and M14.
- Approve at least one Phase 2 scenario that incorporates an authorized web application and supports the required instructional pause.
- Validate M12, Phase 2, lab reset paths, reporting artifacts, presentation packages, and the student export against the approved program baseline.
- Activate a cohort POI on a delivery branch and record the delivery go/no-go decision.

## Dynamic Status View

The following Dataview query is a convenience view. The static tables in the controlled documents remain authoritative.

```dataview
TABLE WITHOUT ID
  file.link AS "Program document",
  status AS "Status",
  version AS "Version",
  last_reviewed AS "Last reviewed",
  export AS "Export"
FROM "01-program"
WHERE file.ext = "md"
SORT file.name ASC
```
