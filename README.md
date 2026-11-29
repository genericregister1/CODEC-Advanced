---
id: DOC-001
title: CODEC Advanced Course Repository
type: repository-home
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [repository, course-home, governance]
course_code: COD-ADV-SVK-01
course_title: CODEC Advanced
course_title_short: CODEC Adv.
target_release: "1.0.0"
---

# CODEC Advanced Course Repository

This Obsidian vault is the controlled master-source repository for **CODEC Advanced** (`CODEC Adv.`), catalogue entry `COD-ADV-SVK-01`. It supports an intensive, in-person cybersecurity course focused on authorized network, Windows, Active Directory, and web application penetration testing.

TCOD owns the permanent course baseline. Students receive only generated, allowlisted student material: the baseline course package plus separately generated scenario packages or release bundles when Phase 2 requires them. The master repository is cadre-controlled and must not be distributed directly to students.

## Current Baseline

| Field | Current state |
|---|---|
| Repository baseline | `0.9.0` pre-release |
| Status | In review |
| Target production release | `1.0.0` |
| Course definition | `00-course` developed to 0.9.0 review baseline |
| Program architecture and reference POI | `01-program` developed to 0.9.0 review baseline |
| Modules | M00–M14 developed to `0.9.0 in-review` |
| Laboratories | LAB-01 through LAB-05 rationalized toward `0.9.0 in-review`; LAB-05 now provides Docker-hosted FailSafe for M13 and M14 |
| M13/M14 environment | LAB-05 approved for M13 enumeration and M14 vulnerability validation |
| Assessments, scenarios, resources, and operations | Mixed maturity; active release blockers are tracked by workstream and validation output |
| Repository validation | Structural and presentation validation are required before release. Student export must pass and then receive manual inspection for cadre content, secrets, stale links, and lab-path leakage. |

The repository is being developed directory by directory. A directory-level 0.9.0 baseline means its architecture and content are complete enough for structured review; it does not imply that downstream modules, labs, scenarios, exports, or the whole course are production-ready.

## Primary Entry Points

| Role or need                                                              | Entry point                            |
| ------------------------------------------------------------------------- | -------------------------------------- |
| Course identity, objectives, policy, requirements, and release governance | [[00-course/README\|Course Home]]      |
| Program architecture, sequence, traceability, and scheduling              | [[01-program/README\|Program Home]]    |
| Module content and presentations                                          | [[02-modules/README\|Modules]]         |
| Lab and range setup, validation, reset, and troubleshooting               | [[03-labs/README\|Laboratories]]       |
| Evidence, checks, M12, and Phase 2 observation artifacts                  | [[04-assessments/README\|Assessments]] |
| Phase 2 scenario design and control                                       | [[05-scenarios/README\|Scenarios]]     |
| Student and instructor resources                                          | [[06-resources/README\|Resources]]     |
| AARs and improvement tracking                                             | [[07-reviews/README\|Reviews]]         |
| Authoring templates                                                       | [[08-templates/README\|Templates]]     |
| Validation, export, scaffolding, and presentation tooling                 | [[09-tools/README\|Repository Tools]]  |

## Delivery Model

- **Days 1–5:** M00–M11 are delivered in the protected daily sequence defined by [[01-program/program-of-instruction|the reference POI]].
- **Day 6:** planned stand-down, with controlled activation only for material recovery, safety-driven rescheduling, prerequisite completion, or required lab restoration.
- **Day 7:** M12 is an eight-hour-maximum individual final practical in LAB-04, followed by a 45–60-minute Phase 2 scenario introduction.
- **Days 8–16:** the reference Phase 2 delivery window contains eight scenario-operating days and the formal Day 9 M13/M14 instructional pause. Detailed scenario cycles remain provisional until an approved scenario package is developed.
- **Day 17:** course AAR, evidence/account/workstation cleanup, equipment return, feedback, and graduation. The Phase 2 AAR occurs at the end of Day 16.
- The active cohort [[01-program/program-of-instruction|Program of Instruction]] owns calendar dates, instructor assignments, execution blocks, milestones, and delivery-specific adaptations.
- Course days are not content containers. Modules retain stable identifiers and paths when timing changes.

## Repository Architecture

| Directory | Authority |
|---|---|
| `00-course` | Course-wide definition and governance |
| `01-program` | Program structure, sequencing, traceability, reference POI, and schedule variants |
| `02-modules` | Instructional content, module objectives, demonstrations, checks, and reveal.js presentation sources |
| `03-labs` | Authoritative lab capability, setup, isolation, validation, reset, and troubleshooting |
| `04-assessments` | Evidence requirements, reusable observations, and practical support artifacts |
| `05-scenarios` | Phase 2 scenario definitions, range contracts, cadre control, injects, controlled student-release material, and scenario-specific assessment mappings |
| `06-resources` | Instructor operations, student handbook, worksheets, shared references, and optional course extensions |
| `07-reviews` | AARs, defects, decisions, and improvement backlog |
| `08-templates` | Maintained authoring templates |
| `09-tools` | Validation, export, presentation, and scaffolding tooling |
| `99-archive` | Migration staging, deprecated content, and historical material excluded from active delivery |

## Authoring and Presentation Stack

- Obsidian with Dataview, Templater, and Mermaid support;
- Python 3.11 or later with PyYAML;
- Node.js and npm for local reveal.js presentations;
- Pandoc and a supported PDF engine for optional export workflows; and
- Git for controlled source, delivery branches, review, and release traceability.

See [[AUTHORING-STANDARD|Repository Authoring Standard]] and [[PRESENTATION-STANDARD|Presentation Standard]].

## Instructor Linux Quick Start

From a private Git clone on Parrot, Kali or Debian, as the normal instructor account:

```bash
bash 09-tools/bootstrap_linux.sh
bash 09-tools/present.sh M04
```

The bootstrap prepares the local toolchain; the launcher builds and opens one module with cadre speaker notes. The complete private repository is the cadre working package. Students receive only approved exports. See [[09-tools/README|Repository Tools]] and [[09-tools/presentations/README|Presentation Tools]].

## Validation and Export

Run structural and metadata validation from the repository root:

```bash
source .venv/bin/activate
python 09-tools/validate_vault.py
```

Build a student package only through the approved export tooling and inspect it manually before delivery:

```bash
python 09-tools/export_student_package.py --help
```

A passing structural validator does not replace technical validation of commands, demonstrations, tools, labs, M12, Phase 2, presentations, evidence paths, or student-export boundaries.

## Production-Release Priorities

Before `1.0.0`, the repository must complete and approve:

- module learning objectives and instructional content for M00–M14;
- M12 and Phase 2 assessment/control artifacts;
- at least one approved Phase 2 scenario incorporating the web capability;
- technical validation of student-facing commands, tools, labs, presentations, and alternatives;
- instructor operations, cohort activation, and delivery go/no-go controls;
- student export generation and manual inspection; and
- final TCOD review, approval, release, and support traceability.

Notable changes are recorded in [[CHANGELOG|Course Changelog]].
