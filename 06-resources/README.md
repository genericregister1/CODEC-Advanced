---
id: DOC-070
title: Shared Resources
type: resource-home
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [resources, references, operations]
---

# Shared Resources

`06-resources` contains course-wide material that supports more than one module, lab, or delivery role.

## Contents

- [[instructor-operations/README|Instructor operations]]
- [[student-handbook/README|Student handbook]]
- [[worksheets/README|Worksheets]]
- [[shared-quick-reference/README|Shared quick reference]]
- [[shared-media/README|Shared media]]
- [[course-extensions/README|Course extensions]]

## Resource Boundaries

| Resource type | Location | Export posture |
|---|---|---|
| Student handbook | `student-handbook/` | Student-facing where frontmatter allows |
| Shared quick references | `shared-quick-reference/` | Student-facing where frontmatter allows |
| Common cheat sheets | `shared-quick-reference/common-cheatsheets/` | Student-facing where frontmatter allows |
| Instructor operations | `instructor-operations/` | Cadre-only |
| Shared media | `shared-media/` | Depends on consuming document and manifest |
| Worksheets | `worksheets/` | Depends on worksheet frontmatter |
| Course extensions | `course-extensions/` | Student quickstarts only; cadre files excluded |

General student references do not belong under `03-labs/shared`. Lab-specific quick references remain in each lab folder.


## Course Extensions

`course-extensions/` contains optional add-on material that cadre may introduce when time, student readiness, environment state, and authorization allow it. Extensions are not modules, labs, assessment dependencies, or guaranteed delivery items. Student export is limited to extension quickstarts and explicitly approved student assets. Extension quickstarts are standalone self-study guides because extensions may not be delivered live, but students should still leave the course with complete approved reference material.
