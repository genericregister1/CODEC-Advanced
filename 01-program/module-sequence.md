---
id: DOC-024
title: Module Sequence
type: module-sequence
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre, student]
export: include
last_reviewed: 2026-07-29
tags: []
---
# Module Sequence

## Recommended Flow

```mermaid
flowchart LR
  M00 --> M01 --> M02 --> M03 --> M04 --> M05 --> M06 --> M07 --> M08 --> M09 --> M10 --> M11 --> M12
  M12 --> P2[Phase 2 Scenario]
  P2 --> M13 --> M14
```

## Flexibility

- Modules may span several days.
- Compatible modules may move within the POI when prerequisites remain satisfied.
- M10 may be reduced, expanded, or treated as enrichment.
- M13 and M14 are embedded in Phase 2 but are not tied to scenario injects.

## Prerequisite Control

| Module | Required prior capability |
|---|---|
| M04 | M03 scanning and enumeration |
| M06 | M05 Active Directory overview |
| M07 | Initial credentials or access from M06 |
| M08–M11 | Post-compromise enumeration from M07 |
| M12 | M00–M11 core capabilities |
| M13–M14 | Basic HTTP familiarity and Phase 1 operational discipline |
