---
id: S01-DOC-114
title: S01 Attack Path Map
type: scenario-attack-path-map
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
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
  E --> F[Unsafe maintenance panel / RPI-ROZ-CTRL access]
  F --> G[Controlled own-AD pivot]
  G --> H[dana.cutova first domain user]
  H --> I[elena.blazkova / PLS-ROZ-01 Windows-side position]
  I --> J[Day 13 scoped zuzana.kustarova / PLS-MAT-01 condition]
  J --> K[Narrow matrika/archive write access]
  K --> L[lucia.novakova / broad archive context]
  L --> M[stefan.sykora mayor evidence and delegated control]
  M --> N[svc_backup_ops or equivalent controlled operations path]
  N --> O[Protected domain-validation marker]
  O --> P[Day 15 final-objective gate]
  P --> Q[Combined-team non-AD FPV facility support]
  Q --> R[Day 16 reporting, handback, AAR]
```

## Control notes

- The public VPS/CMS does not provide AD reachability.
- The Pi pivot does not see the Windows-side name-resolution event.
- The mayor does not directly reset protected Domain Admin accounts.
- Protected validation marker is the primary domain-impact proof.
- Final-objective access is shared; municipal AD instances remain isolated.
