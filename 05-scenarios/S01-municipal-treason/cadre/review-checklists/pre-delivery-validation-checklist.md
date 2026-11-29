---
id: S01-DOC-213
title: S01 Pre-delivery Validation Checklist
type: scenario-pre-delivery-validation
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-08-21
tags:
- S01
- review
- validation
- range-reference
scenario: S01
---

# S01 Pre-delivery Validation Checklist

Use this checklist before a cohort runs S01.

## Required validation areas

| Area | Validation expectation |
|---|---|
| A/B/C isolation | No cross-syndicate reachability, credentials, or mutable-state bleed. |
| Public CMS/VPS | Each syndicate can recover intended restricted artifacts through the approved web phase. |
| Day-9 pause/resume | End-of-Day-8 state is preserved and Day 10 resumes equivalently. |
| Wi-Fi credentials | `PLIES_A/B/C` and `Passw0rd!-A/B/C` work only for the intended path. |
| Radio application | `PLS-ROZ-01` runs i-OTO; Case B authorized WinRM observed; test effective Case A Windows management exclusion separately. |
| i-OTO / Pi approved handoff | Students can reach the intended non-domain `RPI-ROZ-CTRL` path after appropriate progression. |
| Controlled AD pivot | Required AD services are reachable through the Pi; prohibited shortcuts remain blocked. |
| AD CS safety | AD CS supports infrastructure certificate needs such as LDAPS without vulnerable templates or ESC-style shortcut paths. |
| GPO / endpoint hardening | SMBv1, SMB signing posture, LDAP signing/channel binding posture, NTLM posture, local admin membership, firewall profiles, RDP/WinRM/admin-source restrictions, PowerShell/audit logging, DC spooler posture, and DNS/time controls are verified. |
| Elena image | Actual `ked_robis_s_idiotmi.png` on PLS-KUL-01 Kultura_Podklady can be read; deployed hash parity with reference PNG needs separate check. |
| Day-13 Elena mailbox clue | Confirm 19 physical domain-profile EMLs and intended `2026-10-23_034.eml`, current clue correspondence or explicit owner waiver, and cadre-controlled evidence gate; test unintended Pi/Case A shortcuts. No mandatory LLMNR event. |
| Share / NTFS ACLs | Evidence-bearing shares and paths use scenario role/resource groups; broad generic write access is removed before placement/live delivery. |
| Archive corpus | Accepted 1,461-file subset/forest is present; Tier 2/3 final mission clues require content-level audit. |
| Mayor/service chain | `stefan.sykora` → `svc_backup_ops` chain behaves as intended without direct protected DA control. |
| Validation marker | Marker present and svc readable/no-add; do not infer executed replication or independent whole-domain impact. |
| Final objective | Shared non-AD environment is isolated from municipal AD and supports approved effects. |
| Student packages | Generated scenario release packages pass disclosure checks. |

## Required evidence

Store validation evidence in the cohort/run record or range validation record. Do not commit credentials or operational secrets to the course repository.

## 27 November 2026 implementation reconciliation

**Pre-live unresolved checks:** confirm i-OTO Pi student SSH-material handoff; Case A host-management service negative matrix (sample B had 5985 listener on both addresses); live CMS/SQLi/secret artifact; distinct RF passwords and cross-team denials; source-reference vs deployed PNG content hash; Elena EML current-secret match (operator-waived but course-owner review needed); Matrika Zuzana list/read/add versus Lucia read/no-add; full GPO/AD CS audit; tiered clues including actual camera/location; Day-9 pause/restart; scheduled/triggered student export; final facility isolation, effects, and recovery. Final enterprise acceptance and single OFF VM snapshot/ROSE archive per VM do **not** close these tests.
