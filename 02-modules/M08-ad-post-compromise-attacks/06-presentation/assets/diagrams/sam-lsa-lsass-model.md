---
id: M08-DIAGRAM-SAM-LSA-LSASS
title: SAM LSA LSASS Model
type: presentation-asset
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-05
tags: [diagram, windows-authentication]
module: M08
---

# SAM / LSA / LSASS Model

```mermaid
flowchart TB
  SAM[SAM\nlocal account store]
  LSA[LSA\nsecurity decision and policy authority]
  LSASS[LSASS.exe\nprocess hosting LSA and active session state]
  SAM --> LSA
  LSA --> LSASS
  LSASS --> Sensitive[Sensitive credential/session material may be present]
```
