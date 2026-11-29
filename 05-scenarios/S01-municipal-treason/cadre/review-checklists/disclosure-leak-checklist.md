---
id: S01-DOC-211
title: S01 Disclosure Leak Checklist
type: scenario-disclosure-checklist
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: 2026-08-21
tags:
- S01
- review
- disclosure
- student-release
scenario: S01
---

# S01 Disclosure Leak Checklist

Use this checklist before building or releasing any S01 student package.

## Early-release leak checks

| Check | Required result |
|---|---|
| Baseline material does not contain Wi-Fi credentials | pass |
| Scenario-start material does not contain default domain password | pass |
| Day-8 instructions do not reveal SQLi as the required path | pass |
| Day-9 pause notice does not expose checkpoint/snapshot implementation | pass |
| Early packages do not reveal `stefan.sykora` culpability | pass |
| Early packages do not reveal `nina.d` final-objective significance | pass |
| Early packages do not reveal AD topology or path-critical host roles | pass |
| Early packages do not reveal Day-13 Windows-side LLMNR condition | pass |
| Early packages do not reveal validation marker location | pass |
| Cadre architecture diagrams are not in student packages | pass |
| Attack-path, inject, intervention, and range-contract control files are not in student packages | pass |
| Student material does not include real unit names | pass |
| Student material preserves A/B/C scope boundaries | pass |

## Review authority

Before release, review should be performed by at least:

- chief instructor;
- range master.

## Stop-release conditions

Stop release if any early package exposes path-critical credentials, mayor culpability, final-objective location, validation marker location, or hidden scenario-control logic before its release condition.

## 27 November 2026 implementation reconciliation

Re-run baseline/scenario-start/each triggered release **after** overlay. Search for new solution material including physical ROZ local admin vs Elena domain profile, the `Kultura_Podklady` localized image location, physical mailbox EML pathname/content, Zuzana Matrika and Lucia narrow rights, virtual `buildadmin` relationship, mayor non-protected service identity, protected marker, i-OTO controller details, real IPs/VMIDs, camera/FPV facility, and any actual operational credentials. Historic filename refs in cadre documents are not authorization for student export. Old Day-13 LLMNR spoiler is no longer a required path, but unintended exposures remain a safety issue.
