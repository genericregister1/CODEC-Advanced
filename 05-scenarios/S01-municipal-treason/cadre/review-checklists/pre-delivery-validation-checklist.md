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
| Radio application | `PLS-ROZ-01` exposes only intended application behavior from Wi-Fi side. |
| Etela / Pi transition | Students can reach the intended non-domain `RPI-ROZ-CTRL` path after appropriate progression. |
| Controlled AD pivot | Required AD services are reachable through the Pi; prohibited shortcuts remain blocked. |
| AD CS safety | AD CS supports infrastructure certificate needs such as LDAPS without vulnerable templates or ESC-style shortcut paths. |
| GPO / endpoint hardening | SMBv1, SMB signing posture, LDAP signing/channel binding posture, NTLM posture, local admin membership, firewall profiles, RDP/WinRM/admin-source restrictions, PowerShell/audit logging, DC spooler posture, and DNS/time controls are verified. |
| Elena image | `stupid-colleagues.png` is placed in the intended Dana/Kultura context. |
| Day-13 Windows event | LLMNR may be enabled globally, but useful events occur only from the intended Windows-side position and are negative before stage and from unintended positions. |
| Share / NTFS ACLs | Evidence-bearing shares and paths use scenario role/resource groups; broad generic write access is removed before placement/live delivery. |
| Archive corpus | Full corpus and seeded evidence are present and searchable. |
| Mayor/service chain | `stefan.sykora` → `svc_backup_ops` chain behaves as intended without direct protected DA control. |
| Validation marker | Protected marker is present and reachable only after intended capability. |
| Final objective | Shared non-AD environment is isolated from municipal AD and supports approved effects. |
| Student packages | Generated scenario release packages pass disclosure checks. |

## Required evidence

Store validation evidence in the cohort/run record or range validation record. Do not commit credentials or operational secrets to the course repository.
