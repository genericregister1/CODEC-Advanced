---
id: DOC-020
title: CODEC Advanced Program Home
type: program-home
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [program, scheduling, traceability, governance]
phase: course-wide
---

# CODEC Advanced Program Home

This directory is the authoritative program-architecture and scheduling layer for **CODEC Advanced** (`COD-ADV-SVK-01`). It converts the approved course definition in [[00-course/README|00-course]] into a sequenced, traceable, and adaptable delivery model without duplicating module, lab, assessment, or scenario content.

> [!important] Authority boundary
> The files in this directory define the reusable program baseline. The active cohort [[01-program/program-of-instruction|Program of Instruction]] is created on a delivery branch and becomes the authority for calendar dates, instructors, execution blocks, approved adaptations, and revision history for that cohort.

> [!warning] Post-population review requirement
> After the remaining repository areas are developed, `01-program` must be reviewed again to replace all TBD values, resolve provisional mappings, complete module-objective traceability, confirm remaining M13 technical-environment ownership, and align the POI, catalog, sequence, and schedule variants with the finalized modules, labs, assessments, and scenarios.

## Baseline Status

| Field | Current value |
|---|---|
| Program baseline | `0.9.0` |
| Status | In review |
| Course baseline dependency | `00-course` version `0.9.0` |
| Reference calendar | 17 numbered days |
| Phase 1 instruction | Days 1–5 for M00–M11 |
| Planned stand-down | Day 6; controlled recovery activation only |
| Phase 1 final practical | Day 7; M12 fixed at 8 hours maximum |
| Scenario introduction | Day 7 after M12; 45–60 minutes |
| Reference Phase 2 window | Days 8–16; 9 days including the Day 9 instructional pause |
| Reference Phase 2 operations | 8 operational days, with Day 9 reserved for M13/M14 |
| Course closeout | Day 17; course AAR, cleanup, feedback, and graduation |
| Active schedule authority | Cohort POI on the delivery branch |
| Module-objective traceability | Program-level mapping complete; detailed module learning objectives pending module development |
| Detailed scenario execution | Provisional; owned by the future approved scenario package |
| M13/M14 environment | LAB-05 approved for M14; M13 remains scaffolded and pending module workstream |

## Program Documents

| Document | Purpose | Audience / export |
|---|---|---|
| [[01-program/program-overview|Program Overview]] | Student-safe explanation of course progression, daily rhythm, and Phase 2 operating model | Cadre and students; included |
| [[01-program/module-catalog|Module Catalog]] | Approved module architecture, reference day, planning duration, objective ownership, lab relationship, and source maturity | Cadre and students; included |
| [[01-program/module-sequence|Module Sequence]] | Prerequisites, reference day placement, adaptation boundaries, and the Phase 2 instructional pause | Cadre and students; included |
| [[01-program/course-traceability-matrix|Course Traceability Matrix]] | Mapping from course objectives to modules, activities, environments, observations, evidence, and deliverables | Cadre; excluded |
| [[01-program/program-of-instruction|Program of Instruction]] | Relative-day reference POI and cohort activation control | Cadre; generated for delivery |
| [[01-program/schedule-variants|Schedule Variants]] | Non-scenario schedule controls, recovery rules, and provisional Phase 2 variation boundaries | Cadre; excluded |

## Program Control Principles

1. Module identifiers, names, paths, objectives, and source content remain stable when delivery dates or block order change.
2. The POI owns course-day and execution-block assignments. Module files do not own calendar placement.
3. The reference sequence is Days 1–5 for M00–M11, Day 6 stand-down, Day 7 for M12 and scenario introduction, Days 8–16 for Phase 2, and Day 17 for course closeout.
4. Prerequisites must remain satisfied when the chief instructor adapts sequence or duration.
5. M10 is required. Its mandatory core implements CO-11; only separately identified enrichment may be reduced or omitted.
6. M12 remains an eight-hour-maximum individual practical in LAB-04 and must precede Phase 2 operations.
7. M13 and M14 are mandatory and occur during a formal Day 9 Phase 2 instructional pause in the reference schedule. Scenario operations then resume.
8. Phase 2 uses cadre-assigned syndicates balanced for technical capability, language support, experience, and working dynamics.
9. The detailed scenario cycles, injects, reporting cadence, and technical milestones remain provisional until an approved scenario package is developed.
10. Material cohort changes are recorded in the active POI revision log; permanent baseline changes require TCOD approval.

## Authoritative Dependencies

| Requirement | Authority |
|---|---|
| Course aim, objectives, policy, completion, and teaching method | [[00-course/README|00-course]] |
| Instructional content and module learning objectives | [[02-modules/README|02-modules]] |
| Lab setup, isolation, validation, reset, and troubleshooting | [[03-labs/README|03-labs]] |
| Evidence and practical observation artifacts | [[04-assessments/README|04-assessments]] |
| Phase 2 scenario content and control | [[05-scenarios/README|05-scenarios]] |
| Daily delivery operations and contingencies | [[06-resources/instructor-operations/README|Instructor Operations]] |
| Release approval and support lifecycle | [[00-course/release-information|Release Information]] |

## Implementation Dependencies Before 1.0.0

- Develop and approve module learning objectives for M00–M14, then replace program-level traceability placeholders with final `MXX-LO-XX` identifiers.
- Resolve the content-placement questions tracked in [[01-program/module-sequence|Module Sequence]] during the relevant module workstreams.
- Complete M13 development against LAB-05 or record an approved M13-specific adjustment; LAB-05 is now the M14 technical environment for review.
- Approve at least one Phase 2 scenario that incorporates an authorized web application, supports the Day 9 pause, and defines the detailed Days 8–16 operating cycle.
- Revisit Phase 2 duration variants after the scenario architecture is approved.
- Validate Phase 2, lab reset paths, reporting artifacts, presentation packages, and the student export against the approved program baseline; M12 is now at `0.9.0` in-review and still requires delivery-time validation before `1.0.0`.
- Activate a cohort POI on a delivery branch and record the delivery go/no-go decision.

## Dynamic Status View

The following Dataview query is a convenience view. The static tables in the controlled documents remain authoritative.

```dataview
TABLE WITHOUT ID
  file.link AS "Document",
  status AS "Status",
  version AS "Version",
  last_reviewed AS "Last reviewed",
  export AS "Export"
FROM "01-program"
WHERE file.ext = "md"
SORT file.name ASC
```
