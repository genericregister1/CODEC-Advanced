---
id: S01-DOC-202
title: S01 Content Placement Manifest
type: scenario-content-placement
status: in-review
version: "1.0.1"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-11-29
tags:
- S01
- artifacts
- placement
- range-reference
scenario: S01
---

# S01 Content Placement Manifest

This manifest defines where S01 artifacts must appear conceptually. Exact filesystem paths, database tables, mailbox formats, object IDs, and deployment mechanisms remain external range/content implementation details unless they are student-visible.

## Syndicate templating

| Value | A | B | C |
|---|---|---|---|
| Domain | `pliesovce-a.reb` | `pliesovce-b.reb` | `pliesovce-c.reb` |
| SSID | `PLIES_A` | `PLIES_B` | `PLIES_C` |
| Wi-Fi password | `Passw0rd!-A` | `Passw0rd!-B` | `Passw0rd!-C` |
| Domain default-password clue | `Passw0rd!` | `Passw0rd!` | `Passw0rd!` |

## Required placement map

| Placement ID | Artifact | Required location concept | Release/trigger | Validation check |
|---|---|---|---|---|
| S01-PLC-001 | Wi-Fi/default-password email | Restricted CMS/VPS content or mailbox/text-file equivalent for each syndicate | Day-10 web phase | Team presents own SSID/password, default-password clue, sender/recipient context, and source location. |
| S01-PLC-002 | CMS proof artifact | Admin-only unpublished content or hidden note | Day-10 web phase | Team presents proof of authenticated restricted-content access without needing OS shell. |
| S01-PLC-003 | Benign CMS noise | Public and restricted municipal event/staff pages | Day 8/10 | Content exists and does not leak path-critical secrets. |
| S01-PLC-004 | Radio maintenance note | Restricted CMS/VPS content and/or radio-system documentation area | Day 10/11 | Team identifies i-OTO v2.0.4 / UTRadio radio-system lead; live CMS placement not proven without receiving AD route. |
| S01-PLC-005 | Elena transition image | dedicated `PLS-KUL-01` `Kultura_Podklady/Fotografie/ked_robis_s_idiotmi.png` share path (reference source filename differs) | Day 12/13 | Team recovers the image and extracts the Elena/`PLS-ROZ-01` clue. |
| S01-PLC-006 | Accepted 1,461-file historical archive subset (original generator was larger) | Archive/registratúra area on `PLS-SRV01` and related subfolders | Day 13/14 | 1,461 historical files/forest in 16 central shares accepted; specific Tier 2/Tier 3 and final mission clues need a separate inspection. |
| S01-PLC-007 | Matrika narrow-write area | Dedicated matrika/archive subfolder associated with `zuzana.kustarova` | Day 13 | Zuzana may list/read/add in `Matrika/Podatelna/Na_vybavenie`; Lucia read/list but add denied (scoped rights accepted). |
| S01-PLC-008 | Secretariat/archive-manager corpus | Broader archive/registratúra area associated with `lucia.novakova` / `PLS-SEK-01` | Day 14 | Lucia is local administrator on Secretariat; Matrika inbox is read-only for her. Broader corpus rights/content not fully verified. |
| S01-PLC-009 | Delegated operations/service path | AD object relationship involving `stefan.sykora` and `svc_backup_ops` | Day 14/15 | AD enumeration shows the misconfigured chain without direct mayor control of protected DA account. |
| S01-PLC-010 | Protected validation marker | Domain-protected validation location controlled by intended late-stage capability | Day 14/15 | Service account read/no-add of protected `S01-Validation$` marker established; equivalent stronger proof requires separate authorization. |
| S01-PLC-012 | Elena physical domain-profile EML clue (not CMS email) | Resolved Elena domain profile, `Documents/Obecna_posta/Prijate/2026/2026-10-23_034.eml`, among 19 physical EMLs/forest | instructor-controlled later Windows stage; **never generic student export** | Presence verified; exact current credential correspondence operator-waived/unverified and must be approved or rechecked. |
| S01-PLC-011 | Final objective tasking and access context | Controlled final-objective release package and final non-AD environment | Day 15/16 | Combined team reaches final objective and reports available cyber-support effects. |

## Negative placement requirements

- Do not place Wi-Fi credentials in baseline or scenario-start student packages.
- Do not place final-objective details before the Day-15 convergence gate.
- Do not make public VPS/CMS artifacts provide direct AD network reachability.
- No mandatory LLMNR/NetNTLM event remains. Prevent unintended Pi/Case A Windows L2/management shortcuts and stage disclosure of the Elena mailbox clue under cadre control.
- Do not expose protected validation marker location in student-facing documents.
- Do not place actual operational unit names in supported-element examples.
