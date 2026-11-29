---
id: S01-DOC-043
title: S01 Accepted Implementation Alignment
type: scenario-range-contract-alignment
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre, range-reference]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, range-contract, implementation-alignment, validation]
scenario: S01
---

# S01 — Accepted Implementation Alignment

This record captures owner-approved implementation conventions that align the CODEC S01 course repository with the accepted cyber-range implementation direction. It does **not** import operator secrets, VMIDs, passwords, backup paths, deployment scripts or other bootstrap-only details into the course repository.

## Accepted implementation conventions

| Area | Accepted repo alignment |
|---|---|
| NetBIOS naming | Use `PLIESOVCEA`, `PLIESOVCEB`, and `PLIESOVCEC` for A/B/C. Do not require a rebuild to use hyphenated NetBIOS names. |
| AD CS | AD CS is present for infrastructure certificate support such as LDAPS. It is not an intended S01 attack path. Vulnerable templates and ESC-style certificate-abuse paths are prohibited. |
| LLMNR | LLMNR may remain globally enabled as the lab baseline. Useful name-resolution events must remain stage-gated, syndicate-local and unavailable from unintended positions. |
| Mayor/service path | The accepted domain-impact chain is the implemented narrow path: `stefan.sykora` reset/control relationship to `svc_backup_ops`, `svc_backup_ops` replication-rights relationship, then the protected validation marker. |
| IT group naming | Use implemented `GG_IT` naming for the normal IT role group. |
| Shares and NTFS ACLs | Keep the scenario architecture requirement for role/resource-group-based access. If the lab currently has broad generic share permissions, fix the lab rather than relaxing the repository contract. |
| Backup state | Successful backups are treated as implementation evidence. Backup verification remains a pre-live execution check, not a reason to change the scenario architecture. |

## Required verification additions

The range validation packet must include evidence for:

- AD CS template, enrollment and CA-permission review proving no vulnerable templates or ESC-style shortcut path;
- GPO/endpoint hardening verification for SMBv1, SMB signing posture, LDAP signing/channel binding posture, NTLM posture, local administrator membership, firewall profiles, RDP/WinRM/admin-source restrictions, PowerShell/audit logging, DC spooler posture, and DNS/time controls;
- LLMNR pre-stage negative testing and approved-stage positive testing;
- share/NTFS ACL matrix proving evidence-bearing shares are narrowed before artifact/corpus placement and live delivery;
- final backup/snapshot evidence for each participating lab instance;
- A/B/C parity and cross-syndicate isolation validation.

## Scope boundary

This document is a course-side alignment record. The external cyber-range repository remains authoritative for concrete deployment procedure, secrets, operator-only bootstrap records, VM identities, exact backup commands and live infrastructure state.

## 27 November 2026 implementation reconciliation

The accepted 27 November 2026 implementation supersedes older i-OTO/Etela, LLMNR, OU, LAPS/no-reuse and backup-state assertions to the extent they conflict: actual i-OTO v2.0.4; Elena-domain EML clue; English `OU=Pliesovce`; ten virtual `buildadmin` locals/forest; Case B authorized WinRM; 16 central SMB shares, 1,461 historic files/forest, 363 virtual placements/forest plus 19 physical EMLs/forest; narrow Matrika Zuzana Modify versus Lucia Read; six native delegated ACL assertions/forest; one protected `lab-final-recovery` OFF snapshot and ROSE backup/VM, restore integrity waived. External CMS/RF, Case A negative exposure, Pi student handoff, complete stage rehearsal and final facility remain open. Normative contract text uses original IDs (especially superseded `LLMNR-*`) pending course-owner approval, not automatic version promotion. See [[05-scenarios/S01-municipal-treason/cadre/review-checklists/s01-2026-11-27-as-built-alignment|As-built evidence]].
