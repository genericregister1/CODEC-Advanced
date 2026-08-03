---
id: REVIEW-M00-DEVELOPMENT-REPORT
title: M00 Course Introduction Development Report
type: development-report
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [m00, development-report, validation, implementation]
module: M00
---

# M00 Course Introduction Development Report

## Scope Delivered

This change set fully develops `02-modules/M00-course-introduction/` as the M00 `0.9.0` in-review benchmark package. It also updates the minimal direct dependencies required for evidence naming, evidence reporting, Day 1 POI wording, traceability, the cohort environment brief template, and known backlog items.

M00 remains in the existing canonical directory. No dedicated M00 lab identifier was created.

## Complete Implementation File List

- `01-program/course-traceability-matrix.md`
- `01-program/module-catalog.md`
- `01-program/program-of-instruction.md`
- `02-modules/M00-course-introduction/00-module-overview.md`
- `02-modules/M00-course-introduction/01-instructor-guide.md`
- `02-modules/M00-course-introduction/02-student-notes.md`
- `02-modules/M00-course-introduction/03-lab-integration.md`
- `02-modules/M00-course-introduction/04-instructor-checks.md`
- `02-modules/M00-course-introduction/05-references.md`
- `02-modules/M00-course-introduction/06-presentation/README.md`
- `02-modules/M00-course-introduction/06-presentation/assets/diagrams/connectivity-ladder.svg`
- `02-modules/M00-course-introduction/06-presentation/assets/diagrams/course-flow.svg`
- `02-modules/M00-course-introduction/06-presentation/assets/diagrams/cyber-kill-chain.svg`
- `02-modules/M00-course-introduction/06-presentation/assets/diagrams/environment-model.svg`
- `02-modules/M00-course-introduction/06-presentation/assets/diagrams/evidence-traceability.svg`
- `02-modules/M00-course-introduction/06-presentation/assets/diagrams/virtualbox-modes.svg`
- `02-modules/M00-course-introduction/06-presentation/presentation.yaml`
- `02-modules/M00-course-introduction/06-presentation/slides.md`
- `02-modules/M00-course-introduction/06-presentation/speaker-notes.md`
- `02-modules/M00-course-introduction/assets/README.md`
- `02-modules/M00-course-introduction/assets/demonstrations/README.md`
- `02-modules/M00-course-introduction/assets/demonstrations/linux-expected-output.md`
- `02-modules/M00-course-introduction/assets/demonstrations/network-expected-output.md`
- `02-modules/M00-course-introduction/assets/demonstrations/network-failure-scenarios.md`
- `02-modules/M00-course-introduction/assets/demonstrations/workstation-readiness-fallback.md`
- `02-modules/M00-course-introduction/assets/exercise-files/README.md`
- `02-modules/M00-course-introduction/assets/exercise-files/linux-text-processing-practice.txt`
- `02-modules/M00-course-introduction/assets/exercise-files/m00-evidence-practice-record.md`
- `02-modules/M00-course-introduction/assets/exercise-files/m00-workstation-readiness-record.md`
- `03-labs/shared/common-cheatsheets/19-evidence-handling-reporting-and-reset.md`
- `04-assessments/evidence-requirements.md`
- `04-assessments/reporting/lightweight-evidence-report.md`
- `07-reviews/improvement-backlog.md`
- `08-templates/README.md`
- `08-templates/course/cohort-environment-brief-template.md`
- `08-templates/reports/lightweight-evidence-report-template.md`
- `CHANGELOG.md`
- `07-reviews/M00-course-introduction-development-report.md`


## File-by-File Change Report

| File area | Change summary |
|---|---|
| `02-modules/M00-course-introduction/00-module-overview.md` | Replaced scaffold with full module purpose, scope, exclusions, duration, objectives, POI mapping, completion evidence, prerequisites, and downstream enablement. |
| `02-modules/M00-course-introduction/01-instructor-guide.md` | Added complete 480-minute delivery guide with transitions, demonstrations, commands, expected interpretation, student activities, fallback, and remediation. |
| `02-modules/M00-course-introduction/02-student-notes.md` | Added full beginner-friendly student notes using the revised M04-style Obsidian callout pattern, complete Linux/networking examples, evidence workflow, workstation readiness, and Cyber Kill Chain content. |
| `02-modules/M00-course-introduction/03-lab-integration.md` | Defined M00 as embedded readiness practical, no lab ID, bare-metal Kali source-system model, VirtualBox GUI inspection, isolation boundaries, and fallback. |
| `02-modules/M00-course-introduction/04-instructor-checks.md` | Added objective traceability, immediate-feedback questions, practical observation record, evidence acceptance criteria, readiness threshold, remediation, and consolidated readiness decision. |
| `02-modules/M00-course-introduction/05-references.md` | Added internal authority list, official technical references, version-sensitive notes, revalidation triggers, and placeholder register. |
| `02-modules/M00-course-introduction/assets/` | Added student-safe readiness/evidence templates and Linux practice data plus cadre-only demonstration and fallback materials. |
| `02-modules/M00-course-introduction/06-presentation/` | Added Reveal.js-compatible M00 presentation package, manifest, README, 38-slide deck, speaker notes, and original SVG diagrams. |
| `01-program/` | Updated M00 status/version, CO-01 traceability, M00 milestone evidence, and Day 1 screenshot wording from Greenshot to Kali/XFCE screenshot workflow. |
| `03-labs/shared/common-cheatsheets/19-evidence-handling-reporting-and-reset.md` | Aligned shared evidence, naming, raw-output, screenshot, and reset guidance to the approved M00 evidence model. |
| `04-assessments/` and `08-templates/reports/` | Expanded evidence requirements, active lightweight evidence report, and reusable template with approved fields and filename convention. |
| `08-templates/course/cohort-environment-brief-template.md` | Added reusable cohort environment brief template for hosting-organization adaptation. |
| `08-templates/README.md` | Added the new cohort environment brief template to the template inventory. |
| `07-reviews/improvement-backlog.md` | Added backlog items for lab bare-metal Kali normalization, LAB-02 topology, evidence package refinement, first-delivery observations, and student vault packaging. |
| `CHANGELOG.md` | Recorded M00 benchmark development and direct dependency updates. |

## Authoritative Files Reviewed

- `00-course/course-overview.md`
- `00-course/course-objectives.md`
- `00-course/course-policies.md`
- `00-course/student-requirements.md`
- `00-course/assessment-strategy.md`
- `00-course/delivery-and-teaching-method.md`
- `00-course/glossary.md`
- `01-program/program-overview.md`
- `01-program/program-of-instruction.md`
- `01-program/module-catalog.md`
- `01-program/course-traceability-matrix.md`
- `03-labs/README.md`
- `03-labs/shared/common-cheatsheets/19-evidence-handling-reporting-and-reset.md`
- `04-assessments/evidence-requirements.md`
- `04-assessments/reporting/lightweight-evidence-report.md`
- `08-templates/README.md`
- `08-templates/reports/lightweight-evidence-report-template.md`
- `09-tools/validate_vault.py`
- `09-tools/presentations/validate_presentations.py`
- `09-tools/presentations/build_presentations.py`
- `09-tools/export_student_package.py`
- `02-modules/M04-exploitation-basics/` benchmark module
- Supplied `Cyber Kill Chain.md`
- Supplied revised M04 `02-student-notes.md`
- Supplied `M00 clarifications.md`

## Decisions Implemented

- M00 is an eight-hour, 480-minute technical-baseline module under `P1-M00-01`.
- M00 has no dedicated lab identifier.
- Workstation readiness is an embedded readiness practical and instructor-led verification workflow.
- The assigned bare-metal Kali host is the normal source system / attack host / attack machine / attack box.
- Kali VMs are not used as source systems in M00.
- VirtualBox readiness is checked through the GUI, not through mandatory `VBoxManage` student commands.
- One designated VM is started and inspected; students do not boot every target.
- Students do not create/modify VirtualBox networks or snapshots unless explicitly directed.
- M00 uses Kali/XFCE `xfce4-screenshooter`, not a Windows screenshot tool.
- Student notes use the revised M04 beginner-friendly Obsidian callout style.
- `apt update` and `cowsay` are the only approved package-change student exercise.
- Service start/restart is instructor demonstration only.
- Nmap/scanning remains in M03; M00 uses local state, route, DNS, sockets, `nc`, and `curl` for readiness checks.
- Evidence filename convention is `DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>`.
- Evidence marking appears at package/folder and formal report level; raw command output remains unmodified.
- Cyber Kill Chain mapping is non-exclusive and used as methodology, not as an exact technical procedure.
- MITRE ATT&CK is mentioned only as a complementary model.

## Unresolved Placeholders

| Placeholder | Required value | Owner | Resolution point |
|---|---|---|---|
| `M00-PLH-001-APPROVED-EVIDENCE-ROOT` | Approved evidence storage root | Hosting organization/backend operators | Before student vault deployment |
| `M00-PLH-002-COHORT-SUBMISSION-ROUTE` | Approved submission platform/location | Hosting organization/backend operators | Before Day 1 delivery |
| `M00-PLH-003-COHORT-ENVIRONMENT-BRIEF` | Completed cohort environment brief | Chief instructor/hosting organization | Before instructor rehearsal |
| `M00-PLH-004-COHORT-BUILD-MANIFEST` | Approved OS, applications, VirtualBox, VM versions | Backend operators | Before workstation validation |
| `M00-PLH-005-APPROVED-LOCAL-TEST-ENDPOINT` | Hostname/IP and permitted tests | Backend operators | Before networking rehearsal |
| `M00-PLH-006-DESIGNATED-READINESS-VM` | VM used for startup check | Chief instructor/backend operators | Before delivery |
| `M00-PLH-007-COHORT-ROE-BRIEF` | Cohort-specific authorization additions | Chief instructor | Before opening briefing |
| `M00-PLH-008-CLASSROOM-SERVICE-LIST` | Available services and access methods | Hosting organization | Before student package publication |
| `M00-PLH-009-SUPPORT-CONTACT-PATH` | Technical support/escalation route | Chief instructor/hosting organization | Before Day 1 delivery |

## Validation Report

| Check | Result | Notes |
|---|---|---|
| Repository structure/frontmatter validator | PASS | `python 09-tools/validate_vault.py` |
| Presentation validator | PASS | `python 09-tools/presentations/validate_presentations.py` |
| Student markdown export | PASS | `python 09-tools/export_student_package.py --profile markdown-only` |
| M00 app-import presentation build | PASS | `python 09-tools/presentations/build_presentations.py --module M00 --profile app-import` |
| Standalone student/cadre presentation build | LIMITED | Build script correctly requires local Reveal.js runtime. This environment could not build standalone packages because `reveal.js` is not installed and the configured package registry did not provide `reveal.js@6.0.1`. Source structure and app-import build validated. |
| Duration total | PASS | M00 delivery segments total 480 minutes. |
| Module identifiers | PASS | M00 directory, frontmatter, manifest, and slide deck identify M00 consistently. |
| Objective identifiers | PASS | M00-LO-01 through M00-LO-08 are consistently referenced. |
| Student/cadre separation | PASS | Cadre-only guides/checks/demo expected output remain `export: exclude`; student notes and templates remain student-safe. |
| Presentation assets | PASS | SVG diagram references resolve. |
| Stale scaffold text | PASS | M00 scaffold placeholders were replaced. |
| Changed-file scope | PASS | Changes are limited to M00 and direct dependencies approved for M00 development. |

## Validator Limitations

The repository validator does not fully prove technical accuracy, all internal heading links, duration arithmetic, command correctness, objective traceability semantics, or student/cadre semantic leakage. Manual and scripted supplemental checks were performed for M00-specific issues, but technical rehearsal on the delivered Kali cohort image remains required before validation status.

## Student Export Impact Report

- M00 student notes are included in student export.
- Student-safe readiness and evidence templates are included.
- Cadre instructor guide, instructor checks, lab integration, references, demo expected output, fallback scenarios, and this report are excluded.
- The new cohort environment brief template is cadre-only; completed cohort details should be distributed through the approved cohort process, not as generic student export source.
- `dist/` generated exports were not manually edited.

## Presentation Build Impact Report

- M00 now contains a complete Reveal.js-compatible presentation source package.
- `app-import` build succeeds and is suitable for the course platform import flow.
- Standalone builds require local Reveal.js installation via the presentation tooling dependency model.
- Original SVG diagrams are stored in `06-presentation/assets/diagrams/` and referenced from `slides.md`.
- Speaker notes are slide-keyed and cadre-only.

## Improvement Backlog Additions

- Normalize all draft lab references from Kali VM to bare-metal Kali source host.
- Rework LAB-02 topology and source-address documentation.
- Refine evidence-package handling after M00 first delivery.
- Capture first-run M00 failure points and remediation patterns.
- Define the complete deployable student Obsidian vault package outside this module package.

## Recommended Local Git Commit

Subject:

```text
feat(m00): develop course introduction benchmark
```

Description:

```text
Develop M00 Course Introduction as a 0.9.0 in-review benchmark module. Add the full module overview, instructor guide, student notes, lab-readiness integration, instructor checks, references, presentation package, diagrams, readiness/evidence assets, and direct evidence/POI/template dependencies. Align screenshot workflow to Kali/XFCE, adopt the approved evidence filename convention, add a cohort environment brief template, and record follow-on lab and vault packaging backlog items.
```

## PowerShell Review and Commit Commands

```powershell
git status --short
git diff --stat
git diff --check
```

Inspect intended changes:

```powershell
git diff -- 01-program/course-traceability-matrix.md 01-program/module-catalog.md 01-program/program-of-instruction.md

git diff -- 02-modules/M00-course-introduction

git diff -- 03-labs/shared/common-cheatsheets/19-evidence-handling-reporting-and-reset.md 04-assessments/evidence-requirements.md 04-assessments/reporting/lightweight-evidence-report.md 08-templates/reports/lightweight-evidence-report-template.md

git diff -- 07-reviews/improvement-backlog.md 08-templates/README.md CHANGELOG.md
```

Stage the intended files:

```powershell
git add -- '01-program/course-traceability-matrix.md' '01-program/module-catalog.md' '01-program/program-of-instruction.md' '02-modules/M00-course-introduction/00-module-overview.md' '02-modules/M00-course-introduction/01-instructor-guide.md' '02-modules/M00-course-introduction/02-student-notes.md' '02-modules/M00-course-introduction/03-lab-integration.md' '02-modules/M00-course-introduction/04-instructor-checks.md' '02-modules/M00-course-introduction/05-references.md' '02-modules/M00-course-introduction/06-presentation/README.md' '02-modules/M00-course-introduction/06-presentation/assets/diagrams/connectivity-ladder.svg' '02-modules/M00-course-introduction/06-presentation/assets/diagrams/course-flow.svg' '02-modules/M00-course-introduction/06-presentation/assets/diagrams/cyber-kill-chain.svg' '02-modules/M00-course-introduction/06-presentation/assets/diagrams/environment-model.svg' '02-modules/M00-course-introduction/06-presentation/assets/diagrams/evidence-traceability.svg' '02-modules/M00-course-introduction/06-presentation/assets/diagrams/virtualbox-modes.svg' '02-modules/M00-course-introduction/06-presentation/presentation.yaml' '02-modules/M00-course-introduction/06-presentation/slides.md' '02-modules/M00-course-introduction/06-presentation/speaker-notes.md' '02-modules/M00-course-introduction/assets/README.md' '02-modules/M00-course-introduction/assets/demonstrations/README.md' '02-modules/M00-course-introduction/assets/demonstrations/linux-expected-output.md' '02-modules/M00-course-introduction/assets/demonstrations/network-expected-output.md' '02-modules/M00-course-introduction/assets/demonstrations/network-failure-scenarios.md' '02-modules/M00-course-introduction/assets/demonstrations/workstation-readiness-fallback.md' '02-modules/M00-course-introduction/assets/exercise-files/README.md' '02-modules/M00-course-introduction/assets/exercise-files/linux-text-processing-practice.txt' '02-modules/M00-course-introduction/assets/exercise-files/m00-evidence-practice-record.md' '02-modules/M00-course-introduction/assets/exercise-files/m00-workstation-readiness-record.md' '03-labs/shared/common-cheatsheets/19-evidence-handling-reporting-and-reset.md' '04-assessments/evidence-requirements.md' '04-assessments/reporting/lightweight-evidence-report.md' '07-reviews/improvement-backlog.md' '08-templates/README.md' '08-templates/course/cohort-environment-brief-template.md' '08-templates/reports/lightweight-evidence-report-template.md' 'CHANGELOG.md' '07-reviews/M00-course-introduction-development-report.md'
```

Verify staged changes:

```powershell
git diff --cached --stat
git diff --cached --check
git status --short
```

Commit:

```powershell
git commit -m "feat(m00): develop course introduction benchmark"
```

Confirm working tree:

```powershell
git status --short
```
