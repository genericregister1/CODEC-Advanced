---
id: LAB-SHARED-SCRIPTS-README
title: LAB Shared Scripts
type: lab-shared-scripts
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [labs, shared, scripts, automation]
---

# LAB Shared Scripts

Use this directory only for scripts that support multiple lab environments or the overall lab deployment workflow.

Examples of acceptable content include:

- multi-lab deployment wrappers;
- shared validation helpers;
- shared reset orchestration;
- package integrity helpers; and
- common automation used by more than one lab.

Do not place student cheat sheets, module exercises, per-VM setup scripts, credentials, or one-off walkthrough material in this folder. Per-lab automation belongs in each lab's `scripts/` directory.

No shared scripts are approved in the current `0.9.0` baseline.
