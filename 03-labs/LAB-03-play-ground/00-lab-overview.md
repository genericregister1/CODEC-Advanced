---
id: LAB-03-OVERVIEW
title: LAB-03 — Play Ground
type: lab-overview
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: '2026-08-07'
tags: [active-directory, lab-03, pivoting, persistence-awareness]
lab: LAB-03
modules:
- M06
- M07
- M08
- M09
- M10
- M11
---
# LAB-03 — Play Ground

## Purpose

Authoritative laboratory capability supporting: M06, M07, M08, M09, M10, M11. M11 adds a controlled internal-only pivot target used only for approved reachability validation and LAB-03 final-state handling.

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
