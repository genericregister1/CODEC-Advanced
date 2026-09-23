---
id: M09-FALLBACK-OUTPUT-MAP
title: M09 Fallback Output Map
type: fallback-output-map
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [fallback, instructor-only, active-directory, domain-compromise]
module: M09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 Fallback Output Map

> [!danger] Cadre only
> Use this file only when live LAB-03 execution drifts or a student cannot continue due to a lab-state issue. Do not use it to bypass required student execution when the lab is healthy. Do not add raw hashes, keys, tickets, credentials, or complete command transcripts to this file.

## Fallback Principles

- Preserve the learning objective, not the full operational path.
- Provide sanitized output categories and interpretation prompts.
- Record that fallback was used.
- Return to live execution as soon as the lab state permits.
- Never distribute raw credential material through fallback.

## Approved Fallback Triggers

| Trigger | Allowed fallback | Instructor note |
|---|---|---|
| `ehrmantraut` handoff missing | Revalidate or restore the M08 handoff state using cadre procedure. | Record dependency failure against M08/LAB-03. |
| DCSync rights fail unexpectedly | Provide sanitized DCSync output categories and continue concept interpretation. | Do not provide raw dump values. |
| Diskshadow/backup path fails due to lab drift | Provide sanitized artifact-presence evidence and supporting-material explanation. | Repair lab state after class. |
| Offline extraction fails from mismatched artifacts | Provide sanitized extraction category output. | Use to teach database/supporting-material dependency. |
| Kerberos ticket validation fails due to time/cache issue | Demonstrate cache/time troubleshooting and provide controlled failure interpretation. | Do not proceed to unrelated proof. |
| Silver-ticket optional expansion cannot run | Use comparison table and SPN/key alignment questions only. | Required demonstration can remain conceptual. |

## Sanitized Output Categories

Use labels such as:

```text
<PLACEHOLDER - SANITIZED DCSYNC OUTPUT CATEGORY>
<PLACEHOLDER - SANITIZED NTDS EXTRACTION OUTPUT CATEGORY>
<PLACEHOLDER - SANITIZED GOLDEN TICKET VALIDATION RESULT>
<PLACEHOLDER - SANITIZED SILVER TICKET VALIDATION RESULT>
<PLACEHOLDER - SANITIZED CONTROLLED VALIDATION RESULT>
```

Do not add private lab solution values to this repository file.

## Fallback Record

| Field | Value |
|---|---|
| Date |  |
| Instructor |  |
| Cohort |  |
| Student or group |  |
| Trigger |  |
| Fallback used |  |
| Learning objective preserved |  |
| Live-lab repair required |  |
| Follow-up owner |  |
