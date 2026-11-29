---
id: S01-DOC-221
title: S01 Validation Evidence Index
type: scenario-validation-evidence-index
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre, range-reference]
export: exclude
last_reviewed: 2026-08-21
tags: [S01, validation, evidence, in-review]
scenario: S01
---

# S01 Validation Evidence Index

## Purpose

This index defines the evidence records expected after S01 enters `0.9.0 in-review`. It prevents validation evidence from being confused with authored scenario content.

## Expected evidence records

| Evidence ID | Evidence record | Related gate | Owner | Storage expectation |
|---|---|---|---|---|
| S01-EVID-VAL-001 | End-to-end rehearsal record | S01-GATE-001 | chief instructor / range master | course-run or review packet |
| S01-EVID-VAL-002 | Range-contract validation record | S01-GATE-002 | range master | range-validation packet |
| S01-EVID-VAL-003 | CMS/VPS artifact placement evidence | S01-GATE-003 | range/content owner | range/content packet |
| S01-EVID-VAL-004 | Archive corpus placement evidence | S01-GATE-004 | content owner / range master | range/content packet |
| S01-EVID-VAL-005 | Elena transition image placement evidence | S01-GATE-005 | range/content owner | range/content packet |
| S01-EVID-VAL-006 | Mayor-to-validation-marker path evidence | S01-GATE-006 | range master | range-validation packet |
| S01-EVID-VAL-007 | Final-objective environment validation evidence | S01-GATE-007 | range master / chief instructor | range-validation packet |
| S01-EVID-VAL-008 | Staged-release operation rehearsal evidence | S01-GATE-008 | chief instructor / cadre | review packet |
| S01-EVID-VAL-009 | Student release leak-check sign-off | S01-GATE-009 | chief instructor / range master | review packet |
| S01-EVID-VAL-010 | Manual review sign-off | S01-GATE-010 | course owner / reviewer | review packet |

## Repository boundary

This file lists required evidence. It does not require the evidence artifacts themselves to be committed to the course repository. Cohort-specific screenshots, exported logs, range validation output, deployment-specific records, or signature pages may be stored in the approved review or validation record system for that course run.

## 27 November 2026 implementation reconciliation

## Evidence reconciliation — scope rather than new gate closure

The accepted as-built handover plus its referred native AD/validation/closeout records are **external** evidence and must not be copied as credential-bearing logs into this repository. `S01-EVID-VAL-002`: 18/18 domain auth each, native ACL 6/6 each; A 0/10 attempted local-admin with non-A expected secret explicitly accepted inconclusive; B/C each 10/10; B/C/A central 16/16 admin shares and targeted Culture/Matrika/marker tests. `S01-EVID-VAL-004`: 1,461 historical files/forest and 363 virtual placements/forest parity accepted; mission-tier document presence open. `S01-EVID-VAL-005`: image path/read yes; reference-vs-deployed binary equality open. `S01-EVID-VAL-006`: mayor-service ACL and marker permission only, no executed reset/replication. `S01-EVID-VAL-001/003/007/008/009/010`: missing complete rehearsal, CMS, facility, release QA and formal approval respectively. Final virtual recovery 36/36 OFF snapshots/archives; integrity/restore waived; physical recovery operator-confirmed. New EML correspondence was REVIEW/UNVERIFIED and operator-waived; course-owner acceptance remains required. See [[05-scenarios/S01-municipal-treason/cadre/review-checklists/s01-2026-11-27-as-built-alignment|As-built Reconciliation]].
