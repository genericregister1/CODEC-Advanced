---
id: M08-DIAGRAM-KERBEROASTING
title: Kerberoasting Flow
type: presentation-asset
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-31
tags: [diagram, kerberos, active-directory]
module: M08
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# Kerberoasting Flow

```mermaid
flowchart LR
  User[Authenticated domain user] --> SPN[SPN-backed service account]
  SPN --> Ticket[Request service ticket]
  Ticket --> Crack[Offline cracking attempt]
  Crack --> Impact[Service-account impact]
  Impact --> Stop[Stop before M09 follow-through]
```
