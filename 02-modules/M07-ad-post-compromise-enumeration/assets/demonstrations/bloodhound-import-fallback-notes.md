---
id: M07-ASSET-BLOODHOUND-FALLBACK
title: M07 BloodHound Import Fallback Notes
type: demonstration-fallback-output
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [m07, bloodhound, sanitized-output, fallback]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 BloodHound Import Fallback Notes

These notes are sanitized fallback material. They support the M07 BloodHound learning objective without embedding a full graph dataset or LAB-03 solution path.

## Import Confirmation Example

```text
<BLOODHOUND-FALLBACK-IMPORT>
File ingest completed.
Objects imported: users, groups, computers, domains, OUs, containers.
Relationship data imported: group membership, local group membership, selected session or remote-access relationship categories.
```

Teaching point: import confirmation must be recorded before analysis claims are made.

## Current User Node Example

```text
<BLOODHOUND-FALLBACK-CURRENT-USER>
Search query: user:<CURRENT_USER>
Node type: User
Domain: <DOMAIN>
Visible relationships: group membership and host relationship categories
```

Teaching point: students must identify the current identity in the graph before making path claims.

## Bounded Relationship Example

```text
<BLOODHOUND-FALLBACK-RELATIONSHIP>
Observed relationship category: local-administrator or group-membership relationship
Start node: <CURRENT_USER_OR_GROUP>
Related node: <COMPUTER_OR_GROUP>
M07 conclusion: relationship observed and recorded
M08 question: Does this relationship support an approved post-compromise attack path?
```

Teaching point: M07 records the relationship and question. It does not execute the path.

## Common Import Issues

| Symptom | Likely cause | Instructor action |
|---|---|---|
| Upload rejected | Wrong format, corrupted ZIP, collector mismatch | Use fallback and schedule tool validation |
| Objects import but relationships are sparse | Limited collection method or collector issue | Record limitation and explain collection scope |
| Current user not found | Wrong account naming, failed import, wrong domain | Recheck user format and collector output |
| Graph shows attractive path | Student may attempt M08 action | Stop, record bounded question, defer execution |

## Instructor Use

Use this file only when:

- BloodHound CE local service fails;
- collector output cannot be generated in time;
- import fails due to version mismatch; or
- the class needs a sanitized relationship example before M08.

Do not distribute this as a full answer key.
