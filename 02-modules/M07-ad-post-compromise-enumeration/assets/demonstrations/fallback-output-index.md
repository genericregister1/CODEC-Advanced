---
id: M07-ASSET-FALLBACK-INDEX
title: M07 Fallback Output Index
type: demonstration-fallback-index
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [m07, fallback, demonstrations, ldap, bloodhound]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 Fallback Output Index

Use fallback material only when live LAB-03 collection is unavailable, unstable, or would consume disproportionate class time. Fallback does not erase the live failure; students must record the limitation.

## Fallback Categories

| Category | File | Use |
|---|---|---|
| ldapdomaindump excerpts | `ldapdomaindump-sanitized-excerpts.md` | Demonstrate output-family interpretation without raw lab dump |
| BloodHound import notes | `bloodhound-import-fallback-notes.md` | Demonstrate CE import confirmation and bounded relationship finding |
| Host enumeration | Instructor-provided live or projected output | Use only when Windows shell path is unavailable |
| NXC / Impacket | Instructor-provided terminal output | Use only when authentication or network instability blocks student execution |

## Instructor Rules

- Announce when fallback is used.
- Require students to write “fallback used” in evidence.
- Preserve the same interpretation questions as live execution.
- Do not provide final M08 solution paths.
- Do not provide exact secrets or private command-pack values.
- Open a lab validation issue after delivery if fallback was needed for core activity.

## Student Evidence Requirement When Fallback Is Used

Students must record:

```text
Live step attempted:
Failure or limitation observed:
Fallback artifact used:
What the fallback demonstrates:
What remains unproven in my live lab:
Instructor initials or confirmation:
```
