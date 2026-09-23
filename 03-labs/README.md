---
id: DOC-040
title: Laboratories
type: lab-home
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [labs, range, validation, deployment]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# Laboratories

`03-labs` is the authoritative course area for laboratory capability: topology, setup, isolation, validation, reset, deployment support, and lab-specific quick references.

The lab repository supports the current Phase 1 baseline:

| Lab                                                                                                         | Status    | Version | Primary modules | Delivery purpose                                                 |
| ----------------------------------------------------------------------------------------------------------- | --------- | ------: | --------------- | ---------------------------------------------------------------- |
| [[LAB-01-file-transfers/00-lab-overview\|LAB-01 — File Transfers]]                                          | validated | `1.0.0` | M02             | Controlled file-transfer practice                                |
| [[LAB-02-scanning-enumeration-exploitation/00-lab-overview\|LAB-02 — Scanning, Enumeration & Exploitation]] | in-review | `0.9.0` | M03, M04        | Discovery, enumeration, and controlled introductory exploitation |
| [[LAB-03-play-ground/00-lab-overview\|LAB-03 — Play Ground]]                                                | validated | `1.0.0` | M06–M11         | Active Directory practice environment                            |
| [[LAB-04-proving-grounds/00-lab-overview\|LAB-04 — Proving Grounds]]                                        | in-review | `0.9.0` | M12             | Phase 1 final practical environment                              |
| [[LAB-05-web-app/00-lab-overview\|LAB-05 — Web Application]]                                                | in-review | `0.9.0` | M13; M14        | Debian 12 Docker-hosted FailSafe web application                 |

## Navigation

- [[lab-index|Lab index]]
- [[lab-export-manifest|Laboratory student export manifest]]
- [[shared/README|LAB shared support]]
- [[../06-resources/shared-quick-reference/common-cheatsheets/00-common-cheatsheets-index|Course-wide common cheat sheets]]

## Ownership Boundary

Labs own environment capability and readiness. Modules own teaching sequence, exercises, demonstrations, and student-facing instructional flow. Assessments own evidence and grading artifacts.

| Content | Authoritative location |
|---|---|
| Lab topology, addresses, VM roles, snapshots, setup, reset, and validation | `03-labs` |
| Course-wide reusable cheat sheets | `06-resources/shared-quick-reference/common-cheatsheets/` |
| Student evidence model and report templates | `04-assessments` |
| Module demonstrations, checks, and learning sequence | `02-modules` |
| Presentation sources and build metadata | `02-modules/MXX-*/06-presentation/` |

## Export Boundary

Student packages are generated only through `09-tools/export_student_package.py` and approved export metadata. In this directory, student-eligible lab material is limited to approved `02-quick-reference.md` files and explicitly allowed assets.

Cadre-only material includes lab guides, validation checklists, credentials, intended attack chains, setup steps, reset procedures, and troubleshooting details.

> [!danger] Isolation required
> These environments contain intentionally vulnerable systems. Run them only in the approved VirtualBox lab networks, from approved source systems, during authorized course activity.

> [!warning] Stop-work conditions
> Stop technical activity when a route, interface, target, credential, service, file, or system state is outside the approved lab boundary; when a student reaches public or non-course infrastructure; or when a lab cannot be restored to the expected baseline.
