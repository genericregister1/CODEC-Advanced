---
id: DOC-042
title: Laboratory Student Export Manifest
type: lab-export-manifest
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [labs, export, allowlist, distribution-control]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# Laboratory Student Export Manifest

The machine-readable [[03-labs/lab-export-manifest.yaml|lab-export-manifest.yaml]] file is the authoritative default-deny allowlist for **lab-specific non-Markdown assets** eligible for inclusion in generated student packages.

Student-facing Markdown files are controlled by their own frontmatter and the repository export profile. Course-wide shared quick references are controlled from `06-resources`, not from the lab manifest.

## Current Allowlist Summary

| Capability       | Student-eligible lab content                                                                                          |
| ---------------- | --------------------------------------------------------------------------------------------------------------------- |
| LAB-01           | Student quick reference and approved cover image                                                                      |
| LAB-02           | Student quick reference and approved cover image                                                                      |
| LAB-03           | Student quick reference and approved cover image                                                                      |
| LAB-04           | Student quick reference and approved cover image                                                                      |
| LAB-05           | Student quick reference only; setup, source, seed data, validation, endpoint answer keys, and solution paths excluded |
| Shared resources | Managed under [[../06-resources/shared-quick-reference/README\|Shared Quick Reference]], outside the lab manifest     |

Lab setup guides, credentials, validation checklists, reset procedures, troubleshooting, scripts, application source, database seed data, infrastructure details, and cadre-only content remain excluded unless both the file metadata and export tooling expressly allow them.

## Version Semantics

`schema_version` in the YAML file identifies the manifest format. 

## Change Control

- Update the YAML manifest only for lab-specific assets.
- Use resource frontmatter and export tooling for course-wide shared quick references.
- Validate every changed path against the student export before delivery.
- A listed path remains subject to its file-level export metadata and the repository export profile.
- Manually inspect the generated package for cadre content, credentials, PII, source-control details, and broken links.
