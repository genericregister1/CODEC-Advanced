---
id: DOC-019
title: Release Information
type: release-information
status: in-review
version: 0.9.0
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-19
tags:
  - release
  - governance
  - traceability
phase: course-wide
target_release: 1.0.0
target_approval_date: 2026-08-31

---

# Release Information

## Release Model

This document controls the CODEC Advanced course-baseline release. Cohort-specific dates, assignments, adaptations, scenario selection, range-contract binding, and delivery decisions belong in the active [[01-program/program-of-instruction|Program of Instruction]]. Baseline student-package build details belong in the generated course export manifest. Phase 2 scenario-package and release-bundle build details belong in the separately generated scenario export manifest.

Only the latest TCOD-approved production release is supported.

## Current Release State

| Field | Value |
|---|---|
| Course title | CODEC Advanced |
| Catalogue entry | `COD-ADV-SVK-01` |
| Current baseline | `0.9.0` |
| Current status | In review |
| Scaffold baseline | `0.1.0` pre-release |
| Target production release | `1.0.0` |
| Target approval date | 2026-08-31 |
| Release title | CODEC Advanced |
| Permanent owner | TCOD |
| Approval authority | TCOD |
| Formal approval record | Pending |
| Supported version | Latest approved release only |

The target date is not an approval. Version `1.0.0` becomes active only when TCOD records approval and the release candidate satisfies the required validation and export controls.

## Versioning

CODEC Advanced uses semantic versioning:

- **Major** — objective, architecture, policy, assessment model, or compatibility change that materially changes the course baseline.
- **Minor** — new module, major capability expansion, new scenario, significant lab expansion, or material student-facing addition that remains compatible with the current major version.
- **Patch** — corrections, validated technical updates, reference updates, lab fixes, presentation corrections, and low-risk wording improvements that do not change objectives or architecture.

Version values must be quoted in YAML frontmatter.

## Release Lifecycle

| State | Meaning | Required control |
|---|---|---|
| `draft` | Content is incomplete or actively being developed. | Author review |
| `in-review` | Content is complete enough for structured technical, policy, and editorial review. | Peer review and defect resolution |
| `validated` | Content has required reviewers, approval, release date, and validation evidence. | TCOD approval |
| `deprecated` | Content remains available for transition or historical reference but is not approved for new delivery. | Replacement identified |
| `archived` | Content is retained for history and excluded from active delivery. | Archive control |

## Review Cycle

A mandatory pre-delivery review begins no later than three months before each scheduled course. Review scope includes:

- objectives and traceability;
- course policy and rules-of-engagement assumptions;
- module content and presentations;
- commands, tools, and references;
- workstations, labs, snapshots, and range services;
- M12 and Phase 2 readiness;
- student export boundaries;
- known defects and previous AAR actions; and
- hosting-organization requirements.

Event-driven review begins whenever a material defect, safety issue, lab incompatibility, policy conflict, platform change, vulnerability change, or delivery lesson is identified.

Urgent technical corrections are handled immediately or as soon as practicable. TCOD approves patches before release. Emergency delivery workarounds may be authorized by the chief instructor and must be recorded in the active POI and improvement backlog; they do not automatically modify the permanent baseline.

## Release Approval Gates

A production release requires:

1. Course objectives, module mappings, labs, checks, and deliverables are traceable.
2. Student-facing content is technically reviewed and version-sensitive commands are validated.
3. Labs and range dependencies are identified, isolated, resettable, and documented.
4. M12 and Phase 2 control artifacts are complete and tested.
5. Course policies, distribution controls, and evidence handling are approved.
6. The student export builds successfully and contains no cadre-only material or personal information.
7. Repository validation passes or all accepted exceptions are documented.
8. Required reviewers and approval authority are recorded.
9. Source and build traceability are captured.
10. TCOD records the approval and effective date.

A separate documented go/no-go decision is required for each delivery under [[00-course/instructor-requirements#Validation and Go/No-Go Authority|Instructor Requirements]]. Release approval does not replace delivery readiness.

## Traceability Record

The release record must capture:

| Field | Requirement |
|---|---|
| Course version | Required |
| Content version | Required |
| Cohort identifier | Required for delivery and export builds |
| Source branch | Cadre-only; required |
| Source commit | Cadre-only; required |
| Build timestamp | Required |
| Export profile | Required |
| Student-package build identifier | Student-visible |
| Lab package versions | Required |
| Selected Phase 2 scenario and version | Required when Phase 2 is delivered |
| Range contract ID and version | Required when Phase 2 is delivered |
| Range implementation release/version | Required when Phase 2 is delivered |
| Range-contract validation record | Required when Phase 2 is delivered |
| Scenario-package build identifier | Required when Phase 2 student material is generated |
| Presentation runtime version | Required |
| Approval record | Cadre-only; required for validated release |
| Known exceptions | Required when applicable |

## Student-Visible Release Data

Each generated student package must expose only:

- course title;
- course version;
- release date or effective date;
- student-package build identifier;
- cohort identifier where approved; and
- a statement that the package is the controlled student distribution.

The student package must not expose source branches, source commits, internal reviewers, approval discussions, personal names, cadre-only notes, scenario-control material, or issue-tracker content.

## Student Export Policy

A fresh baseline student export is generated before every course, even when no source changes have occurred. Previously exported student packages are not supported for a new delivery.

Phase 2 scenario material is **not** included in the generic course student export. The selected scenario uses the separate scenario-package generator under `09-tools`. That generator builds only allowlisted, student-safe material for the selected scenario, syndicate, and release action. It determines technical eligibility for release; cadre retain authority for the actual disclosure time and recipient.

The export process must:

- use an approved profile;
- include only `export: include` or specifically generated student-safe content;
- reject links to excluded cadre content where configured;
- include approved reveal.js presentation packages;
- generate a release manifest;
- preserve course version and build traceability; and
- be manually inspected before delivery.

The export configuration and tooling are maintained under [[09-tools/README|Repository Tools]].

## Distribution and Licensing

CODEC Advanced prioritizes FOSS and open-source tooling, but the course content itself is controlled training material and is not publicly licensed or publicly distributed.

- Approved partners may receive the complete repository or approved packages.
- Students receive only approved generated student material: the baseline course export plus explicitly released scenario packages or bundles when applicable.
- Students may retain issued student materials for authorized professional use.
- Public or external onward redistribution requires TCOD approval.
- Master source, lab appliances, credentials, scenario-control material, and cadre content are not student deliverables.

## Deprecation and Archive

No fixed deprecation period is currently defined. When a release is superseded:

- the latest approved release becomes the only supported baseline;
- old student exports are not reused for new cohorts;
- historical releases may be retained for audit, comparison, or migration;
- deprecated content must identify its replacement where available; and
- archived content must be excluded from active exports and delivery navigation.

## Issue and Change Routes

| Route | Current control |
|---|---|
| Issue reporting | `TBD` pending infrastructure approval |
| Content maintenance | TCOD-designated role |
| Patch approval | TCOD |
| Delivery workaround | Chief instructor, recorded in POI and improvement backlog |
| Release approval | TCOD |

Until the issue-reporting route is approved, material issues must be recorded in [[07-reviews/improvement-backlog|Improvement Backlog]] through the locally approved repository workflow.
