---
id: DOC-042
title: Laboratory Student Export Manifest
type: lab-export-manifest
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-07-31
tags: [labs, export, allowlist, distribution-control]
---

# Laboratory Student Export Manifest

The machine-readable [[03-labs/lab-export-manifest.yaml|lab-export-manifest.yaml]] file is the authoritative default-deny allowlist for laboratory content eligible for inclusion in generated student packages.

## Current Allowlist Summary

| Capability | Student-eligible content |
|---|---|
| LAB-01 | Student quick reference and approved cover image |
| LAB-02 | Student quick reference and approved cover image |
| LAB-03 | Student quick reference and approved cover image |
| LAB-04 | Student quick reference and approved cover image |
| Shared | Approved common-cheatsheet Markdown files |

Lab setup guides, credentials, validation checklists, reset procedures, troubleshooting, infrastructure details, and cadre-only content remain excluded unless the authoritative YAML manifest and export profile expressly allow them.

## Change Control

- Update the YAML manifest, not this summary, to change export behavior.
- Validate every changed path against the student export before delivery.
- A listed path remains subject to its file-level export metadata and the repository export profile.
- Manually inspect the generated package for cadre content, credentials, PII, source-control details, and broken links.
