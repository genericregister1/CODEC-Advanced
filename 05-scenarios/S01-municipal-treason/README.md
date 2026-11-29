---
id: S01-DOC-001
title: S01 Scenario Package Control
type: scenario-package-control
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [S01, municipal-treason, phase-2, scenario-control]
scenario: S01
---

# S01 — Municipal Treason — Scenario Package Control

S01 is the first-run CODEC Advanced Phase 2 scenario. This package is authoritative for **what Municipal Treason is supposed to represent and require** once approved through the course review process. The separate cyber-range repository remains authoritative for **how those requirements are deployed**.

> [!important] Scenario package maturity
> Pass 1 establishes the scenario/range architecture, Pass 2 establishes the cadre exercise-control layer, Pass 3 establishes the controlled student release package, Pass 4 establishes artifact/control manifests and readiness checklists, Pass 5 records consistency review, and Pass 6 closes file-level 0.9.0 readiness items. S01 is now `0.9.0 in-review`; remaining activities are manual review, rehearsal, range validation, placement evidence, and release sign-off before any later `1.0.0 validated` promotion.

## Scenario identity

- Scenario ID: `S01`
- Title: **Municipal Treason**
- Scenario version: `0.9.0` (`in-review`, file-level review readiness integrated)
- Range contract: `S01-RANGE-001` v`0.9.0` (`in-review`)
- Delivery profile: reference Phase 2 Days 8–16
- Operational S01 days: Day 8 and Days 10–16
- Day 9: S01 access/progression pause while M13/M14 run in LAB-05
- Syndicates: exactly A, B, C

## Canonical instance model

One logical municipal enterprise is authored once and instantiated three times:

| Syndicate | AD / public namespace | NetBIOS | Mutable enterprise state |
|---|---|---|---|
| A | `pliesovce-a.reb` | `PLIESOVCEA` | A-only |
| B | `pliesovce-b.reb` | `PLIESOVCEB` | B-only |
| C | `pliesovce-c.reb` | `PLIESOVCEC` | C-only |

A/B/C enterprise instances remain logically isolated. Day-15 convergence gives the combined team access to a **separate non-AD final-objective environment**; it does not merge or route the municipal AD instances together.

## Authoritative Pass 1 navigation

- [[00-scenario-overview|Scenario Overview]]
- [[05-scenarios/S01-municipal-treason/architecture/README|Architecture Control]]
  - [[05-scenarios/S01-municipal-treason/architecture/00-organizational-model|Organizational Model]]
  - [[05-scenarios/S01-municipal-treason/architecture/01-logical-network-architecture|Logical Network Architecture]]
  - [[05-scenarios/S01-municipal-treason/architecture/02-identity-and-ad-model|Identity and AD Model]]
  - [[05-scenarios/S01-municipal-treason/architecture/03-services-and-applications|Services and Applications]]
  - [[05-scenarios/S01-municipal-treason/architecture/04-security-and-trust-boundaries|Security and Trust Boundaries]]
  - [[05-scenarios/S01-municipal-treason/architecture/05-shared-range-services|Shared Range Services]]
  - [[05-scenarios/S01-municipal-treason/architecture/06-scenario-state-and-continuity|Scenario State and Continuity]]
  - [[05-scenarios/S01-municipal-treason/architecture/07-pass1-authority-and-open-items|Pass 1 Authority and Open Items]]
- [[05-scenarios/S01-municipal-treason/range-contract/README|Range Contract Control]]
  - [[05-scenarios/S01-municipal-treason/range-contract/01-range-requirements|Human-readable Requirements]]
  - [[05-scenarios/S01-municipal-treason/range-contract/02-validation-matrix|Validation Matrix]]
- [[05-scenarios/S01-municipal-treason/cadre/README|Cadre Control]]
- [[05-scenarios/S01-municipal-treason/student/README|Student Release Control]]
- [[05-scenarios/S01-municipal-treason/assessment/README|Scenario Assessment Mapping]]

Machine-readable control files:

- `scenario.yaml`
- `range-contract/range-contract.yaml`
- `student/release-manifest.yaml`

## Pass 1 fixed owner decisions

- `RPI-ROZ-CTRL` is a **non-domain-joined Linux/Raspberry-Pi radio-control system** with controlled routed/proxy reachability into only its owning syndicate AD environment.
- `RPI-ROZ-CTRL` must not provide unintended Windows L2/multicast or early management shortcuts; the former mandatory LLMNR event is superseded.
- `PLS-ROZ-01` is domain joined and exposes the intended radio-control application to the syndicate-local Wi-Fi side without becoming a router, NAT device, L2 bridge, or unintended Windows-management path into AD.
- Wi-Fi handshake/PSK cracking is **not a required S01 path**. Students obtain their team Wi-Fi credential from an artifact recovered from the assigned public VPS/CMS during the Day-10 web phase.
- Supplied person and organization names are authoritative fictional S01 scenario identities. No external research is required to validate or replace them.
- A/B/C NetBIOS names follow the implemented lab convention: `PLIESOVCEA`, `PLIESOVCEB`, and `PLIESOVCEC`.
- AD CS is present for infrastructure certificate support such as LDAPS; it is not an intended S01 exploitation path and vulnerable templates / ESC paths must not be introduced.
- LLMNR global state was not fully attested; a useful deterministic LLMNR event is **not required**. Unintended early exposure remains a prohibited shortcut.
- The accepted domain-impact path is the implemented narrow chain: `stefan.sykora` reset/control relationship to `svc_backup_ops`, `svc_backup_ops` replication-rights relationship, then the protected validation marker.
- The implemented normal IT role group is `GG_IT`.


## Pass 4 artifact and validation readiness

Pass 4 adds the scenario artifact-control layer under `artifacts/`, including VPS/CMS artifact specifications, archive-corpus manifest, representative archive artifacts, Elena transition image instructions and source asset, final-objective artifact control, validation-marker control, and content placement expectations. It also adds cadre review checklists for disclosure, student-release QA, pre-delivery validation, rehearsal, and Pass 4 readiness.

The full municipal archive corpus, deployed CMS database/files, exact final-objective device inventory, and rehearsal evidence remain external/generated or cohort-run records until later validation.

## Current maturity boundary

S01 is now `0.9.0 in-review`. No known repository-file blocker remains before manual review. The remaining items are review, validation and delivery gates: end-to-end rehearsal evidence, range-contract validation evidence, deployed CMS/archive/final-objective placement evidence, staged-release rehearsal, and chief-instructor/range-master sign-off. These are tracked under `cadre/review-checklists/` and should be closed before any later `1.0.0 validated` promotion.

## Pass 2 exercise-control layer

Pass 2 adds the cadre-only scenario-control layer under `cadre/`, including master scenario state, delivery model, daily control, attack paths, inject controls, supported-element role cards, intervention playbook, and assessment/evidence mapping.

Pass 2 does not reopen the Pass 1 architecture. It fixes the official path through SQLi-derived VPS/CMS artifacts, VPS-derived Wi-Fi credentials, non-domain Pi pivoting, staged Windows-side credential transition, mayor non-protected delegation, protected validation marker, and Day-15/16 final-objective control.

## Student release navigation

- [[05-scenarios/S01-municipal-treason/student/README|Student Release Control]]
- `student/release-manifest.yaml`
- `student/baseline/`
- `student/scenario-start/`
- `student/scheduled/`
- `student/triggered/`
- `student/on-request/`
- `student/syndicate-specific/`
- `student/reporting/`

## 27 November 2026 implementation reconciliation

The 27 November 2026 A/B/C enterprise build is **operator-accepted for its scoped tests**, but course release remains `0.9.0 in-review`. The former mandatory Day-13 LLMNR/NetNTLM event is superseded by a controlled Elena-domain-profile EML → Zuzana Matrika evidence transition (current clue-content match waived/unverified). Actual radio app is **i-OTO v2.0.4 / UTRadio**; its Pi SSH handoff needs owner confirmation. Ten virtual workstation `buildadmin` accounts/forest intentionally reuse a local credential; Case B WinRM is approved, Case A effective management exposure remains unresolved. The central 1,461-file subset, Culture image mapping, 19 Elena EMLs and single final 36-VM recovery baseline are recorded in the [[05-scenarios/S01-municipal-treason/cadre/review-checklists/s01-2026-11-27-as-built-alignment|cadre-only as-built record]]. CMS/RF/final objective/release/rehearsal gates remain open.
