---
id: M07-ASSET-BLOODHOUND-MAP
title: M07 BloodHound Output Map
type: exercise-file
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-29
tags: [m07, bloodhound, output-map, graph-analysis]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 BloodHound Output Map

BloodHound collectors usually produce a ZIP archive or JSON files. Exact filenames vary by collector, version, timestamp, and collection method.

## Common Object Files

| Pattern | Typical meaning | M07 use |
|---|---|---|
| `*_users.json` | User objects | Find current user node and identity context |
| `*_groups.json` | Group objects | Identify memberships and privileged group awareness |
| `*_computers.json` | Computer objects | Identify workstation/server relationships |
| `*_domains.json` | Domain objects | Confirm imported domain context |
| `*_gpos.json` | Group Policy Objects | Awareness only in M07 |
| `*_ous.json` | Organizational units | Context only |
| `*_containers.json` | Containers | Context only |

## Relationship Data May Include

- sessions;
- local group memberships;
- ACL / permission relationships;
- domain trusts;
- GPO links;
- RDP group membership;
- DCOM group membership;
- PSRemote group membership;
- AD CS / certificate services data;
- object properties;
- SPN target information; and
- SMB / LDAP / NTLM-related configuration.

## Required M07 BloodHound Finding

Record only:

```text
Import confirmation
Current user node
One group/computer/local-administrator relationship
One bounded M08 candidate question
```

## Evidence Questions

- Which collector produced the file?
- Where is the archive or JSON output stored?
- Did BloodHound CE accept the upload?
- What node did you search for?
- Which edge or relationship supports your observation?
- What question should M08 test next?

## Do Not Do in M07

- Do not execute the path.
- Do not request or crack Kerberos tickets.
- Do not dump credentials.
- Do not move laterally.
- Do not change domain objects.
- Do not report a graph relationship without evidence.
