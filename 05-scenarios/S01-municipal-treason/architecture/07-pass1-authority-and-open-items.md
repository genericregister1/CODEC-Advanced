---
id: S01-DOC-018
title: S01 Pass 1 Authority and Implementation Alignment
type: scenario-design-control
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, pass-1, authority, implementation-alignment]
scenario: S01
---

# S01 — Pass 1 Authority and Implementation Alignment

## Integrated authority order

Where upstream material conflicts, use this order:

1. explicit course-owner decisions in the CODEC S01 workstream;
2. fixed decisions in the current S01 scenario framework;
3. accepted implementation alignment records in this repository;
4. completed Scenario/AD Pass 1 design extract;
5. completed Cyber Range Pass 1 range extract;
6. older upstream design material.

The S01 package is the course delivery authority after review. The separate cyber-range repository remains authoritative for concrete deployment details such as VMIDs, nodes, bridges, storage, scripts, secrets, backup commands and operator-only bootstrap notes.

## Owner decisions incorporated in the S01 architecture

- Title fixed as **Municipal Treason**.
- Exactly three isolated canonical instances A/B/C.
- A/B/C NetBIOS names follow the accepted implementation convention: `PLIESOVCEA`, `PLIESOVCEB`, and `PLIESOVCEC`.
- AD CS is present for infrastructure certificate support such as LDAPS; it is not an intended S01 exploitation path and shall not introduce vulnerable templates or ESC-style certificate-abuse paths.
- `RPI-ROZ-CTRL` is **not domain joined**.
- Pi has intended controlled routed/proxy reachability into only its own AD; avoid unintended Windows L2/name-resolution shortcuts. The former mandatory event is superseded.
- `PLS-ROZ-01` is domain joined and application-exposed on the local Wi-Fi side without forwarding/bridging into AD.
- Wi-Fi credentials are recovered from the assigned team VPS/CMS; handshake/PSK cracking is removed from the required path.
- The former useful LLMNR event is **not** a required scenario stage. Current global LLMNR posture was not fully attested; unintended Pi/Case A Windows shortcut exposure is still forbidden.
- Day 15 provides combined-team access to a separate final objective; it does not merge A/B/C AD networks.
- Supplied person/organization names are authoritative fictional scenario data and are not externally researched.
- The accepted domain-impact path is the implemented narrow chain: `stefan.sykora` reset/control relationship to `svc_backup_ops`, `svc_backup_ops` directory-replication relationship, then the protected validation marker.
- The accepted normal IT group name is `GG_IT`.

## Pass 1 authoritative but intentionally abstract

The following are fixed at requirement/state level while implementation remains external:

- three isolated public targets and municipal enterprises;
- split DNS behavior;
- A/B/C RF/Wi-Fi isolation;
- intended i-OTO app-first Case A boundary on `PLS-ROZ-01` (effective Case A Windows management exclusion unverified; scoped Case B access accepted);
- non-domain Linux pivot behavior;
- late Elena ordinary domain-profile mailbox clue to Zuzana Matrika (current-content waiver pending course-owner review);
- Day-9 access suspension / Day-8→10 state continuity;
- checkpoint/recovery scopes;
- Day-15 convergence gate and final-objective isolation;
- contract validation categories and evidence expectations.

## External range implementation boundary

The following stay in the external cyber-range implementation and validation records unless they become exercise-visible requirements:

- IP/CIDR/VLAN/overlay/firewall realization;
- exact WireGuard/GAME NET team entitlement mechanism;
- management Wi-Fi segmentation mechanism;
- physical/emulated/hybrid RF implementation and exact SSIDs;
- exact split-DNS technology;
- exact Pi pivot/proxy mechanism;
- exact owner-approved Pi access-material handoff and Elena mailbox content review (no required event emitter);
- which non-path-critical computer objects are live systems;
- checkpoint/snapshot technology and numeric RTO/RPO;
- exact final-objective AP/device inventory;
- validation telemetry and rehearsal evidence;
- operator-only bootstrap files, secrets, VMIDs, backup paths and build scripts.

## Lab-side fixes that remain external to the repo

The course architecture intentionally keeps the scenario share/ACL model. If an implementation temporarily grants broad generic write access to normal shares during build, the range implementation must narrow those share and NTFS permissions before artifact/corpus placement and before live exercise execution.

## Validation reminder

Architecture acceptance does not by itself close the scenario-level live validation gates. Range-contract validation, artifact placement, staged-release rehearsal, final-objective rehearsal and formal sign-off remain tracked under `cadre/review-checklists/`.

## 27 November 2026 implementation reconciliation

Latest operator acceptance supersedes the earlier requirement for a deterministic Day-13 LLMNR credential event and the historical Etela branding. The latest accepted enterprise contains i-OTO v2.0.4, three physical non-domain Pi controllers, local workstation admin reuse, and Elena domain-profile mailbox clue. Original external prerequisites remain design obligations, not verified delivery results. Owner decisions: EML current-secret content waiver, authorized Pi access-material handoff, Case A management ingress, CMS/RF proof and final facility readiness. The Pass 1 historical owner decisions in the body above retain history only where contradicted here.
