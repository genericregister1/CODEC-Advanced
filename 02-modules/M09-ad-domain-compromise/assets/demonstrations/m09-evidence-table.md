---
id: M09-EVIDENCE-TABLE
title: M09 Evidence Table
type: evidence-template
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-22
tags: [evidence, active-directory, domain-compromise, lab-03]
module: M09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 Evidence Table

Use this worksheet to record what each result proves. Do not paste raw hashes, keys, tickets, complete dumps, or reusable credential material into this file.

## Student and Environment

| Field | Value |
|---|---|
| Student |  |
| Date |  |
| LAB-03 instance |  |
| Source host |  |
| Domain | `lospollos.local` |
| Domain controller | `hermanos-dc` |
| Evidence root | `~/labs/play-ground/m09/` |

## Method Evidence

| Technique | Source identity/context | Target/artifact | Output reference | Sensitive handling | Result | Interpretation | Stop boundary |
|---|---|---|---|---|---|---|---|
| DCSync |  |  |  |  |  |  |  |
| Mimikatz DCSync demo | Instructor demo |  |  |  |  |  |  |
| Backup-mediated `NTDS.dit` | `ehrmantraut` | `hermanos-dc` |  |  |  |  |  |
| Offline extraction |  | `NTDS.dit` + supporting material |  |  |  |  |  |
| Golden ticket |  |  |  |  |  |  |  |
| Silver ticket demo/optional |  | `<PLACEHOLDER - SPN>` |  |  |  |  |  |
| Controlled validation |  | `hermanos-dc` SMB/CIFS |  |  |  |  |  |

## M10 Handoff Note

| Prompt | Response |
|---|---|
| What domain-compromise path was proven? |  |
| What identity-control-plane risk was demonstrated? |  |
| What evidence supports the conclusion? |  |
| What sensitive material was protected or masked? |  |
| What was not proven? |  |
| What must not be continued until M10 or M11? |  |
| Recommended M10 starting question |  |
