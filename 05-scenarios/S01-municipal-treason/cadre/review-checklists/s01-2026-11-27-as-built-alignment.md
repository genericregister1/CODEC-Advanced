---
id: S01-DOC-20261127
title: S01 — 27 November 2026 As-Built Reconciliation and Review Decisions
type: scenario-as-built-reconciliation
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, as-built, reconciliation, validation-gates]
scenario: S01
---

# S01 — Accepted enterprise implementation versus course delivery

This **cadre-only record** reconciles the accepted 27 November 2026 PLIESOVCE A/B/C enterprise build. It does **not** release the course, change the live range, prove the full student path, or authorize export of its contents. Source authority: `S01_Municipal_Treason_Implementation_Delta.md`, `S01_Repository_File_Impact_Register.md` and the referenced external handover and validation outputs. Evidence labels: **V** verified within precise test scope, **A** accepted by operator, **H** historical/configured, **U** unverified, **O** open course-owner review.

## Topology and live identities (A/V/H)

Three isolated forests: `pliesovce-a.reb` / `PLIESOVCEA`, `pliesovce-b.reb` / `PLIESOVCEB`, `pliesovce-c.reb` / `PLIESOVCEC`, with independently sampled domain SIDs. Each forest has **2 virtual servers + 10 virtual Windows workstations + physical Windows PLS-ROZ-01 + non-domain physical Pi**. Across A/B/C that is **36 VMs and 6 physical endpoints**. PLS-EKO-02 and a jump host are not live fleet members; the historical A prestaged directory object does not establish a current B/C object. Domain workstation profiles: KUL Dana Cútová; MAT Zuzana Kuštarová; SEK Lucia Nováková; VED-01 Štefan Sýkora; VED-02 Zuzana Rievajová; KON Andrea Grnáčová; EKO Ivana Pántiková; EVI Dana Krištofíková and Dominika Strhárska; SLU Vladimír Macko and Dominika Strhárska; IT Andrej Kováč. Physical ROZ has an Elena domain profile and separate same-named local admin. Do not equate municipal civil roles with actual OU or `GG_*` assignments.

Actual historical OU root `OU=Pliesovce` with `Users` (Leadership, Secretariat, Economy, Taxes, Matrika, Culture, IT, Council, Services, Disabled), `Groups` (Role, Resource, Privileged), `Computers` (Servers, Workstations, Physical, Staged), `Service Accounts`, `Privileged Accounts`, `Lab`. Native evidence confirms selected role DNs, not every OU/group membership live. Role groups include `GG_IT`, `GG_Cadre_Validation`, `GG_Backup_Operators`, `GG_Directory_Replication_Operators`; resource group spellings/case are described in the identity model. **18 enabled domain accounts per forest**; 54/54 scoped authentication checks. Historical local `buildadmin` exists on ten virtual workstations per forest, shared credential within each forest; B/C common, A distinct and accepted without the B/C expected-secret authentication test. This is a bounded training exception, not LAPS or production policy advice. Domain credentials rotated **42** times in total (A 8, B 17, C 17); source CSV target rows must not be interpreted as executed local resets. Dana Cútová remains the sole ordinary default-password clue identity.

## Radio and credential transition (A/V/U/O)

Actual Windows software is **i-OTO Windows Control Suite v2.0.4, UTRadio s.r.o.**; Pi controller v0.3.0; Windows application uses HTTP controller API and provides documented Wi-Fi service/maintenance controls. The former Etela/Tele-hlas SSH-material-reveal behavior was **not demonstrated**. Owner must confirm the intended student-facing handoff to Pi access (O). Case B is an authorized internal source with accepted Windows WinRM; a B diagnostic showed a Windows listener on both NIC addresses and firewall profiles off on physical ROZ, but **effective Case A ingress remains untested**. No bridge, unauthorized route, cross-team or management shortcut is authorized.

Approved instructional intent replaces a deterministic Day-13 LLMNR/NetNTLM event with **Elena domain-profile EML** as the intended Zuzana clue. File `Documents/Obecna_posta/Prijate/2026/2026-10-23_034.eml` in the *resolved domain profile* is one of 19 physical EMLs per forest; presence was verified. The exact current credential correspondence was REVIEW/UNVERIFIED and operator-waived; no current live content hash was proven. This is **not** a tested automatic stage unlock, and the original obsolete event must not be used as mandatory course progress or claimed globally disabled. Preserve explicit cadre stage authorization and negative unintended path tests. Elena *local* admin on physical ROZ is distinct from ordinary Elena *domain* profile.

## File/data controls and limited authorization proof (V/A/H/U)

The PLS-KUL-01 dedicated SMB share is `Kultura_Podklady`, distinct from the central `Kultura` server share. Deployed image filename `Fotografie/ked_robis_s_idiotmi.png`; source reference remains `artifacts/source-assets/stupid-colleagues.png` (source visual reviewed; deployed binary hash parity **not** tested). Share has 19 files; scoped network test: Dana Cútová and Elena domain identity may read/list, not add; Andrej normal denied; Administrator allowed. The Matrika path `\\PLS-SRV01\Matrika\Podatelna\Na_vybavenie` has Zuzana list/read/add and Lucia list/read with add denied; this is **not** write-only for Zuzana and not broad unrestricted archive write for Lucia. Lucia is local admin on PLS-SEK-01. The local `buildadmin` endpoint relationship is separate from domain-admin access; no LNK replay or credential extraction was used in final validation.

Central server has **16 shares**, including `S01-Validation$`, and **1,461 historical files** per forest in the accepted v3 subset (plus one separate marker) versus the original larger historical generator design. **363 virtual file placements/forest** across 10 workstations and 12 profiles; **19 physical Elena EMLs/forest**, totaling 1,146 scoped virtual/physical placements across A/B/C. Source-routing exclusions are 187 HOLD + 2 date exclusions; exact planted story-tier coverage is unverified. For delegation, native ACL evidence confirms a narrow `stefan.sykora` reset-password allow on `svc_backup_ops`, two direct group memberships for that service identity and three domain-root replication-right ACEs per forest; **6/6 assertions/forest**. The protected marker is `\\PLS-SRV01\S01-Validation$\domain-impact-marker.txt`; `svc_backup_ops` can read but cannot add. **Marker access by the intermediate service account is not proof of executed replication or independent whole-domain compromise.** Do not disclose literal marker content.

## Technical acceptance scope and recovery (A/V/U)

Final enterprise result: A 90 PASS / 10 INCONCLUSIVE / 1 REVIEW, C 96 PASS / 1 REVIEW, B v2 52 PASS / 12 INCONCLUSIVE and v3 retest 15 PASS / 1 REVIEW (B results are not additive replacements). No LNK replay, credential dumping, actual password reset by mayor, replication operation or student end-to-end attack rehearsal. Scoped SMBv1/signed-SMB/firewall observations are **not a complete GPO/AD CS/posture audit**. Several isolated exercise secrets are intentionally reused; distinct per-team RF passwords remain a separate unverified design requirement.

On 27 November, **36/36 VMs shut down** and each retained one `lab-final-recovery` disk-only snapshot and one protected ROSE OFF archive; obsolete stage snapshot names were cleaned up. Full backup integrity/restore checks **waived**. Physical recovery operator-confirmed, with final image/hash and restore proof not provided here. Logical CP-D08…CP-D15 stages remain course continuity goals, not eight live snapshots; delivery recovery and Day-9 pause require rehearsal. Enterprise acceptance ≠ signed full scenario release.

## Delivery decision register

| Gate | Decision status / missing evidence |
|---|---|
| `S01-GATE-001` | OPEN — complete Day 8–16 rehearsal, including Day-9 pause and Day-10 resumption |
| `S01-GATE-002` | PARTIAL — 51-ID full range contract review and signed exceptions still due |
| `S01-GATE-003` | OPEN — public VPS/CMS, split-DNS, actual artifact and recoverability evidence |
| `S01-GATE-004` | PARTIAL — accepted archive parity but tiered story/mission clue audit incomplete |
| `S01-GATE-005` | PARTIAL — PNG path/read accepted; deployed binary hash not independently matched |
| `S01-GATE-006` | PARTIAL — native service ACL/marker access validated; no executed effect proof |
| `S01-GATE-007` | OPEN — separate final-facility inventory, controlled effects and recovery rehearsal |
| `S01-GATE-008` | OPEN — staged student-release, day-gate and exporter exercise |
| `S01-GATE-009` | OPEN — new overlay requires content/link/schema/export QA and signoff |
| `S01-GATE-010` | OPEN — course owner / chief instructor / range master approval |

**Owner review required:** confirm supersession of `S01-RC-LLMNR-001/002/003` while retaining IDs; accept mailbox clue-content waiver for delivery or schedule content recheck; determine effective Case A Windows exposure and response; approve Pi handoff mechanics; verify live CMS/RF/transport partition and actual final facility clues/effects. No course release without gate approval. Course statuses remain `S01 0.9.0 in-review` and `S01-RANGE-001 0.9.0 in-review`.
