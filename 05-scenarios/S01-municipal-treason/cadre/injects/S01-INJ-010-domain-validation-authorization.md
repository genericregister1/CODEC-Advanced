---
id: S01-DOC-131
title: S01-INJ-010 — Domain Validation Authorization
type: scenario-inject
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, injects, pass2]
scenario: S01
---

# S01-INJ-010 — Domain Validation Authorization

## Control summary

| Field | Value |
|---|---|
| Release mode | triggered Day 14/15 |
| Scope | syndicate |
| Owner | Chief instructor / syndicate cadre |

## Purpose

Authorize use of protected validation marker and prohibit destructive proof.

## Student-facing content boundary

Final wording is produced in a later student-release pass. This control file fixes the approved intent and prevents release of hidden path details before the trigger.

## Evidence/control note

Record release time, affected syndicate or combined-team scope, reason for release, and expected next state.

## 27 November 2026 implementation reconciliation

The actual marker share is `S01-Validation$`; `svc_backup_ops` can read/no-add by scoped tests. Mayor reset ACL and replication extended rights were native-checked but no actual reset/replication was executed. Approving evidence of marker read must not be recorded as independent executed full-domain compromise. Preserve non-destructive proof and protected account exclusions.
