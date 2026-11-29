---
id: S01-DOC-114
title: S01 Attack Path Map
type: scenario-attack-path-map
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, attack-paths, map]
scenario: S01
---

# S01 Attack Path Map

```mermaid
flowchart TD
  A[Day 8 public terrain and RF discovery] --> B[Day 9 S01 pause / LAB-05 M13-M14]
  B --> C[Day 10 VPS/CMS SQLi to admin-only content]
  C --> D[Recover PLIES_X Wi-Fi credential and Passw0rd! clue]
  D --> E[Day 11 own Wi-Fi and radio application]
  E --> F[i-OTO UI / approved Pi handoff pending evidence]
  F --> G[Controlled own-AD pivot]
  G --> H[dana.cutova first domain user]
  H --> I[elena.blazkova / PLS-ROZ-01 Windows-side position]
  I --> J[Day 13 Elena domain-profile EML clue / Zuzana Matrika]
  J --> K[Narrow matrika/archive write access]
  K --> L[lucia.novakova Secretariat local admin / narrow Matrika read]
  L --> M[stefan.sykora mayor evidence and delegated control]
  M --> N[svc_backup_ops or equivalent controlled operations path]
  N --> O[Protected domain-validation marker]
  O --> P[Day 15 final-objective gate]
  P --> Q[Combined-team non-AD FPV facility support]
  Q --> R[Day 16 reporting, handback, AAR]
```

## Control notes

- The public VPS/CMS does not provide AD reachability.
- The prior scoped Windows name-resolution event is superseded; the Pi must not provide unintended Windows L2/management shortcuts.
- The mayor does not directly reset protected Domain Admin accounts.
- Protected validation marker is the primary domain-impact proof.
- Final-objective access is shared; municipal AD instances remain isolated.

## 27 November 2026 implementation reconciliation

This map is an **intended cadre sequence**, not proof of actual student credential discovery. The `Kultura_Podklady` clue supports physical ROZ Elena local admin; Elena **domain** mailbox is separate; Zuzana can list/read/add in Matrika while Lucia reads without adding; virtual `buildadmin` permits intentionally scoped endpoint reuse but does not confer domain admin. The mayor→service relationship and marker read prove particular native ACLs/access, not executed replication. External CMS/RF and final facility remain unverified.
