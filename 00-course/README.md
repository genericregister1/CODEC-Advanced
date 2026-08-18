---
id: DOC-010
title: CODEC Advanced Course Home
type: course-home
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-17
tags:
  - course-governance
  - course-home
target_release: 1.0.0
target_approval_date: 2026-08-31
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# CODEC Advanced Course Home

This directory is the authoritative course-wide policy and definition layer for **CODEC Advanced** (`CODEC Adv.`), catalogue entry `COD-ADV-SVK-01`. TCOD owns the approved baseline. Cohort scheduling, module implementation, labs, assessments, scenarios, and delivery operations remain authoritative in their assigned repository areas.

> [!important] Controlled baseline
> Host organizations may sponsor and administer a delivery, but they may not change the approved course baseline without TCOD approval. The chief instructor may adapt execution for a specific delivery within the authority defined in [[00-course/delivery-and-teaching-method|Delivery and Teaching Method]].

## Baseline Status

| Field | Current value |
|---|---|
| Course title | CODEC Advanced |
| Short title | CODEC Adv. |
| Catalogue entry | `COD-ADV-SVK-01` |
| Permanent course owner | TCOD |
| Baseline version | `0.9.0` |
| Release status | In review |
| Target production version | `1.0.0` |
| Target approval date | 2026-08-31 |
| Last course-level review | 2026-07-31 |
| Validation state | Structural validation and Markdown-only export QA pass; course and program baselines are complete for review; downstream implementation and final human export inspection remain pending |
| Active development phase | Program baseline review and module-development preparation |
| Supported production version | Latest TCOD-approved release only |

## Course Definition

- [[00-course/course-overview|Course Overview]]
- [[00-course/course-objectives|Course Objectives]]
- [[00-course/delivery-and-teaching-method|Delivery and Teaching Method]]
- [[00-course/student-requirements|Student Requirements]]
- [[00-course/instructor-requirements|Instructor Requirements]]
- [[00-course/assessment-strategy|Assessment Strategy]]
- [[00-course/course-policies|Course Policies]]
- [[00-course/glossary|Course Glossary]]
- [[00-course/release-information|Release Information]]

## Repository Role Entry Points

| Role                        | Primary entry point                                                    | Purpose                                                                |
| --------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Course owner                | [[00-course/release-information \| Release Information]]               | Baseline approval, release governance, and support lifecycle           |
| Chief instructor            | [[01-program/program-of-instruction \| Program of Instruction]]        | Cohort execution, adaptations, milestones, and delivery decisions      |
| Instructor cadre            | [[06-resources/instructor-operations/README \| Instructor Operations]] | Preparation, daily operations, student support, and contingencies      |
| Module lead                 | [[02-modules/README \| Module Index]]                                  | Module-specific instruction, demonstrations, checks, and presentations |
| Range and backend personnel | [[03-labs/README \| Laboratory Index]]                                 | Device, network, lab, and range readiness and recovery                 |
| Assessment coordinator      | [[04-assessments/README \| Assessment Index]]                          | Evidence, practical observations, and completion support               |
| Scenario control            | [[05-scenarios/README \| Scenario Index]]                              | Phase 2 planning, control, observation, and reporting                  |

## Governance Boundaries

| Repository area | Authority |
|---|---|
| `00-course` | Course identity, objectives, requirements, policy, assessment model, terminology, and release governance |
| `01-program` | Program structure, sequence, traceability, POI, and cohort scheduling |
| `02-modules` | Instructional content, module objectives, demonstrations, checks, and reveal.js presentation sources |
| `03-labs` | Authoritative lab and range setup, isolation, validation, reset, and troubleshooting |
| `04-assessments` | Reusable observation criteria, evidence requirements, and final-practical support artifacts |
| `05-scenarios` | Phase 2 scenario design, cadre control, student briefs, injects, and observations |
| `06-resources` | Student handbook, instructor operations, and reusable references |
| `07-reviews` | AARs, defects, decisions, and improvement backlog |
| `08-templates` | Maintained authoring templates |
| `09-tools` | Validation, export, scaffolding, and presentation tooling |

## Known Release Blockers

The following items must be resolved before `1.0.0` approval:

- Complete and approve module learning objectives and detailed module traceability for M00–M14.
- Provide and validate the authoritative M13/M14 web application environment and supporting lab package.
- Complete M12, Phase 2 assessment, scenario, reporting, and instructor-operations artifacts.
- Complete technical validation of all student-facing commands, demonstrations, labs, presentations, and alternative activities.
- Approve an issue-reporting route and replace the current `TBD` control.
- Record the formal approval decision and source/build traceability for the release candidate.
- Generate and inspect a fresh student export to confirm no cadre-only or personally identifying information is exposed.

## Ownership and Support

| Function | Role or route |
|---|---|
| Course owner and content authority | TCOD |
| Release approval authority | TCOD |
| Delivery authority | Chief instructor for the active cohort |
| Content maintenance | TCOD-designated content-maintenance role |
| Issue reporting | `TBD` pending infrastructure approval |
| Contributions | Submit through the approved repository workflow; changes require peer review and TCOD approval before release |

Personal names, personal contact details, internal approval discussions, source branches, and source commits must not appear in student exports.

## Dynamic Status View

The static status table above is the portable authority. The following Dataview query is a convenience view for Obsidian users.

```dataview
TABLE WITHOUT ID
  file.link AS "Document",
  status AS "Status",
  version AS "Version",
  last_reviewed AS "Last reviewed",
  export AS "Export"
FROM "00-course"
WHERE file.ext = "md"
SORT file.name ASC
```

## Change Control

Course-level changes are governed by [[00-course/release-information|Release Information]] and recorded in [[CHANGELOG|Repository Changelog]]. Delivery-specific changes are recorded in the active [[01-program/program-of-instruction|Program of Instruction]]. Material defects, safety issues, policy conflicts, and technical incompatibilities must be added to [[07-reviews/improvement-backlog|Improvement Backlog]].
