---
id: S01-DOC-218
title: S01 0.9.0 Review Gate Register
type: scenario-review-gate-register
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [S01, readiness, in-review, validation-gates]
scenario: S01
---

# S01 0.9.0 Review Gate Register

## Purpose

This file supersedes the earlier Pass 5 blocker list. It records that the repository-file blockers for moving S01 into `0.9.0 in-review` are closed, and it separates **manual review / validation gates** from content blockers.

## 0.9.0 readiness result

| Gate | Status | Evidence location |
|---|---|---|
| Scenario architecture authored | Closed for in-review | Architecture directory and scenario manifest |
| Range-contract requirements authored | Closed for in-review | `range-contract/` |
| Cadre exercise-control layer authored | Closed for in-review | `cadre/` |
| Student release structure authored | Closed for in-review | `student/` and `student/release-manifest.yaml` |
| Artifact-control layer authored | Closed for in-review | `artifacts/` |
| Review and rehearsal checklists authored | Closed for in-review | `cadre/review-checklists/` |
| Known stale placeholder cleanup | Closed for in-review | Pass 5/Pass 6 review notes |
| Student/cadre separation control | Closed for in-review | release manifest, export metadata, leak checklists |

## Manual review and validation gates before validated release

These items do **not** require additional repository authoring before `0.9.0 in-review`, but they must be completed or accepted by the course owner before a later `1.0.0 validated` release.

| ID | Gate | Required evidence | Owner |
|---|---|---|---|
| S01-GATE-001 | Full end-to-end scenario rehearsal | Completed rehearsal record covering Day 8 through final closeout, with deviations and corrective actions. | chief instructor / range master |
| S01-GATE-002 | Range-contract validation | PASS/FAIL record for mandatory `S01-RANGE-001` requirements, including negative isolation tests. | range master |
| S01-GATE-003 | CMS/VPS artifact placement | Evidence that Wi-Fi/default-password email, hidden CMS proof, unpublished/admin artifacts, and benign/noise content are placed and recoverable as intended. | range/content owner |
| S01-GATE-004 | Archive corpus placement | Evidence that the accepted 1,461-file v3 deployed subset and separately validated critical story-tier artifacts align with the archive-corpus manifest. | content owner / range master |
| S01-GATE-005 | Elena transition image placement | Evidence that deployed `ked_robis_s_idiotmi.png` at `PLS-KUL-01` Kultura_Podklady (source `stupid-colleagues.png` binary parity pending) and supports the Elena/`PLS-ROZ-01` transition. | range/content owner |
| S01-GATE-006 | Mayor → `svc_backup_ops` → validation marker path | Native 6/6 delegated ACL assertions/forest accepted, marker svc read/no-add; executed service reset/replication and intended student path not demonstrated. | range master |
| S01-GATE-007 | Final-objective environment validation | Evidence that combined-team access, camera/security-system access, prohibited routing to municipal AD, and Day-16 timebox behavior work as intended. | range master / chief instructor |
| S01-GATE-008 | Staged-release operation rehearsal | Rehearsal showing that scheduled/triggered materials are released by explicit artifact ID or another approved gated method. | chief instructor / cadre |
| S01-GATE-009 | Student release leak-check sign-off | Completed disclosure-leak and student-release QA checklist signed by chief instructor and range master. | chief instructor / range master |
| S01-GATE-010 | Formal review sign-off | Reviewer sign-off that scenario architecture, control files, student releases, artifact controls, assessment mapping, and range-validation evidence are acceptable. | course owner / reviewer |

## Acceptable open implementation items at `0.9.0 in-review`

| Item | Condition |
|---|---|
| Exact physical/RF implementation details | Range validation proves required observable behavior and isolation. |
| Exact hypervisor/network implementation paths | Remain in the external cyber-range repository. |
| Full production-format archive corpus delivery mechanics | Manifest and placement evidence exist; source generator/package may remain external. |
| Final callsigns and liaison names | Course-run specific values can be assigned during delivery planning. |
| Exact tactical timing inside final objective | Chief instructor course timebox and supported-element coordination controls are rehearsed. |

## Promotion guidance

S01 may be treated as `0.9.0 in-review` after this overlay is applied and validation tooling passes. Promotion to `1.0.0 validated` requires the manual review and validation gates above to be closed, waived, or explicitly accepted by the course owner.

## 27 November 2026 implementation reconciliation

**Current Gate dispositions (27 November evidence):** `GATE-001` OPEN (no end-to-end Day 8–16 rehearsal); `002` PARTIAL (scoped enterprise acceptance, no signed 51-ID full contract); `003` OPEN (CMS/VPS and split DNS); `004` PARTIAL (file parity yes, tiered narrative coverage not verified); `005` PARTIAL (localized PNG path/read yes, binary equality unknown); `006` PARTIAL (native ACLs and marker access yes, no executed reset/replication); `007` OPEN (final facility/camera/storage clue); `008` OPEN (staged release test); `009` OPEN (new overlay export/leak signoff); `010` OPEN (formal signoff). No signatures supplied or fabricated. Current repo status stays 0.9.0 in-review; the former claim that no substantive file-level correction remained is historical to the prior review.
