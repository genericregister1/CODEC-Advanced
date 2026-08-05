---
id: M08-DIAGRAM-BOUNDARY
title: M08 Boundary Model
type: presentation-asset
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-05
tags: [diagram, active-directory]
module: M08
---

# M08 Boundary Model

```mermaid
flowchart LR
  M06[M06 initial access] --> M07[M07 enumeration evidence]
  M07 --> M08[M08 controlled post-compromise attacks]
  M08 --> M09[M09 domain-compromise depth]
  M08 --> Evidence[Evidence and cleanup]
  M08 --> Stop[Stop boundary]
```
