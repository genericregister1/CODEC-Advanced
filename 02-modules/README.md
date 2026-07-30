---
id: DOC-030
title: Modules
type: module-index
status: draft
version: 0.1.0
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: 2026-07-29
tags: []
---

# Modules

The module is the primary curriculum unit. Course-day allocation exists only in the POI.

## Catalog

See [[../01-program/module-catalog|Module Catalog]].

## Dataview

```dataview
TABLE phase, capability_area, status, version, labs
FROM "02-modules"
WHERE type = "module-overview"
SORT module ASC
```
