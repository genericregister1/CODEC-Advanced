---
id: M07-ASSET-LDAPDOMAINDUMP-MAP
title: M07 ldapdomaindump Output Map
type: exercise-file
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-29
tags: [m07, ldapdomaindump, output-map, ldap]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 ldapdomaindump Output Map

Use this map to understand the output files created by ldapdomaindump. Exact files may vary by tool version, options, and lab state.

| File family | Typical formats | What to inspect in M07 | Defer |
|---|---|---|---|
| `domain_users` | `.html`, `.json`, `.grep` | Usernames, enabled/disabled state, descriptions, group references | Credential attacks |
| `domain_groups` | `.html`, `.json`, `.grep` | Group names, privileged groups, membership relationships | Privilege abuse |
| `domain_computers` | `.html`, `.json`, `.grep` | Hostnames, operating systems, domain-joined computers | Lateral movement |
| `domain_policy` | `.html`, `.json`, `.grep` | Password and lockout policy observations | Password attacks |
| `domain_trusts` | `.html`, `.json`, `.grep` | Trust existence and direction where present | Trust abuse |
| `domain_users_by_group` | `.html` | Users grouped by membership | Attack-path execution |
| `domain_computers_by_os` | `.html` | Computer inventory grouped by OS | Exploitation |

## Evidence Questions

- Which output directory contains the files?
- Which file family supports your observation?
- Is the result live output or fallback output?
- What does the file prove?
- What does the file not prove?

## Common Misreadings

- Seeing a group name does not mean you can use that group.
- Seeing an SPN does not authorize ticket requesting in M07.
- Seeing a computer object does not authorize lateral movement.
- A missing file family may reflect collection options, permissions, or tool behavior.
- Static LDAP reports are useful evidence, but they do not replace BloodHound graph analysis.
