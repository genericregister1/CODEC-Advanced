---
id: S01-DOC-018
title: S01 Pass 1 Authority and Implementation Alignment
type: scenario-design-control
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-10-09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-10-09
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
- Pi has controlled routed/proxy reachability to only its own AD and cannot observe the later Windows-side scoped name-resolution condition.
- `PLS-ROZ-01` is domain joined and application-exposed on the local Wi-Fi side without forwarding/bridging into AD.
- Wi-Fi credentials are recovered from the assigned team VPS/CMS; handshake/PSK cracking is removed from the required path.
- LLMNR is enabled by design, but useful name-resolution events must be stage-gated, syndicate-local and unavailable from unintended positions.
- Day 15 provides combined-team access to a separate final objective; it does not merge A/B/C AD networks.
- Supplied person/organization names are authoritative fictional scenario data and are not externally researched.
- The accepted domain-impact path is the implemented narrow chain: `stefan.sykora` reset/control relationship to `svc_backup_ops`, `svc_backup_ops` directory-replication relationship, then the protected validation marker.
- The accepted normal IT group name is `GG_IT`.

## Pass 1 authoritative but intentionally abstract

The following are fixed at requirement/state level while implementation remains external:

- three isolated public targets and municipal enterprises;
- split DNS behavior;
- A/B/C RF/Wi-Fi isolation;
- app-only Wi-Fi exposure on `PLS-ROZ-01`;
- non-domain Linux pivot behavior;
- late Windows-side scoped LLMNR/NetNTLM condition;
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
- exact deterministic Day-13 event-emitter mechanism;
- which non-path-critical computer objects are live systems;
- checkpoint/snapshot technology and numeric RTO/RPO;
- exact final-objective AP/device inventory;
- validation telemetry and rehearsal evidence;
- operator-only bootstrap files, secrets, VMIDs, backup paths and build scripts.

## Lab-side fixes that remain external to the repo

The course architecture intentionally keeps the scenario share/ACL model. If an implementation temporarily grants broad generic write access to normal shares during build, the range implementation must narrow those share and NTFS permissions before artifact/corpus placement and before live exercise execution.

## Validation reminder

Architecture acceptance does not by itself close the scenario-level live validation gates. Range-contract validation, artifact placement, staged-release rehearsal, final-objective rehearsal and formal sign-off remain tracked under `cadre/review-checklists/`.
