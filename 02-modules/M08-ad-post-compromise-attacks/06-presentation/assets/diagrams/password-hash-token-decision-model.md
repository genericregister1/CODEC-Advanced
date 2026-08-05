---
id: M08-DIAGRAM-PASSWORD-HASH-TOKEN
title: Password, Hash, Token Decision Model
type: presentation-asset
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-05
tags: [diagram, credential-access]
module: M08
---

# Password, Hash, Token Decision Model

```mermaid
flowchart TD
  Material[Available material] --> Password[Plaintext password]
  Material --> Hash[NT hash]
  Material --> Token[Windows token]
  Password --> PTP[Pass the password]
  Hash --> PTH[Pass the hash]
  Token --> IMP[Token impersonation]
  PTP --> Validate[Validate identity and privilege]
  PTH --> Validate
  IMP --> Validate
  Validate --> Evidence[Record evidence]
  Evidence --> Boundary[Stop or hand off to M09]
```
