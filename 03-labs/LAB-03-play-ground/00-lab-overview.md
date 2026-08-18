---
id: LAB-03-OVERVIEW
title: LAB-03 — Play Ground
type: lab-overview
status: validated
version: "1.0.0"
owner: TCOD
audience:
- cadre
export: exclude
last_reviewed: 2026-08-12
tags: [active-directory, lab-03, pivoting, persistence-awareness]
lab: LAB-03
modules:
- M06
- M07
- M08
- M09
- M10
- M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---
# LAB-03 — Play Ground

## Purpose

Authoritative laboratory capability supporting: M06, M07, M08, M09, M10, M11. M11 adds a controlled internal-only pivot target used only for approved reachability validation and LAB-03 final-state handling.



## Baseline Extensions

LAB-03 includes two Debian-based extension systems in the `0.9.0` baseline:

| System | Purpose | Network |
|---|---|---|
| `los-printer` | M06 printer passback practice environment | `10.10.10.50/24` on the LAB-03 primary network |
| M11 pivot target | Internal-only web health target for pivot validation | `172.16.0.1/24` on internal network `lab03` |

`hermanos-dc` also uses an internal `lab03` interface at `172.16.0.13/24` for the M11 pivot path. The printer emulator and pivot target are part of the LAB-03 appliance baseline, not ad hoc module workarounds.

## Documents

- [[01-lab-guide|Cadre lab guide]]
- [[02-quick-reference|Student quick reference]]
- [[03-validation-checklist|Cadre validation checklist]]

## Content Ownership

Setup, credentials, reset, infrastructure validation, and lab-specific troubleshooting remain authoritative in this directory. Modules link here rather than copying procedures. The M11 internal-only Debian target and threaded health-page package are tracked here so the later LAB-03 rebuild does not lose the pivoting requirement.

## Export Boundary

Only files explicitly listed in [[../lab-export-manifest|lab-export-manifest.yaml]] are eligible for student packages.


## M11 Internal-Only Extension

M11 requires a controlled internal-only Debian target reachable from `hermanos-dc` but not directly reachable from Kali before pivoting. The approved validation endpoint is `http://172.16.0.1/health.txt`, and the expected response is `CODEC-M11-PIVOT-TARGET:OK`.
