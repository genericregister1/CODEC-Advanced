---
id: S01-DOC-170
title: S01 Range Contract Pass 2 Deltas
type: scenario-range-contract-deltas
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, range-contract, pass2]
scenario: S01
---

# S01 Range Contract Pass 2 Deltas

Pass 2 adds requirement specificity for the web artifact, radio-to-Pi transition, allowed pivot services, stage-gated Windows-side event, mayor delegation chain, protected domain validation marker, and final-objective timebox.

The authoritative machine-readable requirements are in `range-contract.yaml`. This file explains the intent of newly added `0.3.0` requirements.

## Added requirement groups

| Group | New requirements |
|---|---|
| Public web | `S01-RC-WEB-003`, `S01-RC-WEB-004` |
| Credential artifacts | `S01-RC-CRED-001` |
| Radio/Pi progression | `S01-RC-ROZ-003`, `S01-RC-ROZ-004`, `S01-RC-RPI-004`, `S01-RC-RPI-005` |
| Scoped name-resolution condition | `S01-RC-LLMNR-003` |
| AD delegation chain | `S01-RC-AD-002`, `S01-RC-AD-003` |
| Validation | `S01-RC-VALID-003` |
| Final objective | `S01-RC-FINAL-004`, `S01-RC-FINAL-005` |

## Important boundary

The course repository does not prescribe exact IP addressing, firewall syntax, hypervisor layout, credential seeding automation, or device implementation. It prescribes the observable behavior and validation conditions the external range must satisfy.

## 27 November 2026 implementation reconciliation

This Pass 2 record is **historical** wherever it demands a deterministic scoped LLMNR/NetNTLM event or Etela maintenance-panel SSH disclosure. The approved newer instructional intent is Elena's ordinary domain-profile EML → Zuzana Matrika inbox, with exact message content waived/unverified; actual radio is i-OTO. Retain the original requirement IDs for traceability. The separate Pi handoff, Case A negative boundary and external final facility require owner review and rehearsal.
