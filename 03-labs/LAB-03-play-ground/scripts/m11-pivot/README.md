---
id: LAB-03-M11-PIVOT-SCRIPTS-README
title: LAB-03 M11 Pivot Scripts
type: lab-script-readme
status: draft
version: "0.1.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [lab-03, m11, pivot, scripts]
lab: LAB-03
modules: [M11]
---

# LAB-03 M11 Pivot Scripts

This folder is reserved for the M11 pivot target setup helper.

The expected future script package is represented by:

```text
codec-m11-pivot-web-full-setup-v1.1.sh
```

Current baseline expectation:

| Item | Value |
|---|---|
| Target OS | Debian Linux VM with desktop environment |
| Network | Internal network `lab03` |
| Target address | `172.16.0.1/24` |
| DC internal address | `172.16.0.13/24` on `hermanos-dc` |
| Health endpoint | `http://172.16.0.1/health.txt` |
| Expected response | `CODEC-M11-PIVOT-TARGET:OK` |

No approved setup helper is currently attached. Validate manually according to the LAB-03 guide and M11 instructor materials.
