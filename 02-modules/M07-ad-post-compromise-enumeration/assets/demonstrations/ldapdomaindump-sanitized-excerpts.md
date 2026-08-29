---
id: M07-ASSET-LDAPDOMAINDUMP-FALLBACK
title: M07 ldapdomaindump Sanitized Excerpts
type: demonstration-fallback-output
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [m07, ldapdomaindump, sanitized-output, fallback]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 ldapdomaindump Sanitized Excerpts

These excerpts are synthetic and sanitized. They demonstrate output categories only. They are not a LAB-03 solution key.

## File Listing Example

```text
<LDAPDOMAINDUMP-FALLBACK-LISTING>
domain_users.html
domain_users.json
domain_users.grep
domain_groups.html
domain_groups.json
domain_groups.grep
domain_computers.html
domain_computers.json
domain_computers.grep
domain_policy.html
domain_policy.json
domain_policy.grep
domain_users_by_group.html
domain_computers_by_os.html
```

## Users Excerpt

```text
<LDAPDOMAINDUMP-FALLBACK-USERS>
sAMAccountName        enabled    memberOf
student.user          TRUE       Domain Users
svc_example           TRUE       Service Accounts
disabled.example      FALSE      Domain Users
```

Teaching point: students identify enabled state, group context, and account naming patterns. They do not infer passwords or perform attacks.

## Groups Excerpt

```text
<LDAPDOMAINDUMP-FALLBACK-GROUPS>
Group name                  Member count
Domain Users                <COUNT>
Local Workstation Admins    <COUNT>
Service Accounts            <COUNT>
```

Teaching point: group names produce investigation questions. They do not prove exploitable privilege by themselves.

## Computers Excerpt

```text
<LDAPDOMAINDUMP-FALLBACK-COMPUTERS>
dNSHostName                         operatingSystem
workstation01.example.local          Windows workstation family
server01.example.local               Windows server family
```

Teaching point: computer inventory supports target and role reasoning. M07 does not perform lateral movement.

## Policy Excerpt

```text
<LDAPDOMAINDUMP-FALLBACK-POLICY>
Minimum password length: <VALUE>
Lockout threshold: <VALUE>
Password history: <VALUE>
```

Teaching point: policy observations affect later planning and evidence. M07 does not begin password attacks.

## Instructor Use

Use these excerpts when live ldapdomaindump fails. Ask students:

1. Which file family supports the observation?
2. What does the observation prove?
3. What does it not prove?
4. What M08 question might it create?
