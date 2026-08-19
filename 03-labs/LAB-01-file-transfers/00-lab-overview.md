---
id: LAB-01-OVERVIEW
title: LAB-01 — File Transfers
type: lab-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [file-transfer, lab-01, m02]
lab: LAB-01
modules: [M02]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# LAB-01 — File Transfers

## Purpose

LAB-01 provides the isolated Ubuntu and Windows environment used by [[../../02-modules/M02-file-transfers/00-module-overview|M02 — File Transfers]]. The required readiness baseline supports:

- Kali Python HTTP to Ubuntu and Windows;
- authenticated SCP between Kali and Ubuntu;
- authenticated temporary SMB between Kali and Windows;
- exact path, size, permission, and SHA-256 verification;
- controlled troubleshooting, evidence, cleanup, and reset; and
- an instructor `certutil` demonstration using a benign local file.

The lab retains additional transfer services for optional expansion and future review. Those services are not M02 completion requirements unless the instructor activates them after core readiness.

## Documents

- [[01-lab-guide|Cadre lab guide]]
- [[02-quick-reference|Student quick reference]]
- [[03-validation-checklist|Cadre validation checklist]]

## Delivery Baseline

```text
Network: 10.10.8.0/24
Kali:   10.10.8.1
Ubuntu: 10.10.8.10
Windows:10.10.8.20
Gateway: none
DNS:     none
Internet:none
Snapshots: baseline
```

The host-only interface name is deployment-specific and must not be hard-coded.

## Content Ownership

Setup, credentials, reset, infrastructure validation, and lab-specific troubleshooting remain authoritative in this directory. M02 owns instructional sequencing, objective evidence, readiness, and the classification of core versus optional methods.

## Export Boundary

Only files explicitly listed in [[../lab-export-manifest|lab-export-manifest.yaml]] are eligible for student packages. The lab guide and validation checklist remain cadre-only.
