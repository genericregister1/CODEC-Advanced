---
id: M07-LAB
title: M07 Lab Integration
type: lab-integration
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-05
tags: [active-directory, lab-03, post-compromise, enumeration]
module: M07
labs: [LAB-03]
---

# M07 Lab Integration

## Laboratory Relationship

M07 uses [[../../03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 — Play Ground]]. The module requires the assigned isolated LAB-03 network, a low-privileged domain credential from M06 or an instructor fallback, and a selected Windows workstation for host-context enumeration.

Do not rebuild LAB-03 as part of M07 delivery. M07 defines the interface it needs and records deferred lab-alignment issues for the LAB-03 redevelopment workstream.

## Required LAB-03 Interface

| Area | Required for M07 | Notes |
|---|---|---|
| Network | Assigned isolated LAB-03 network | Avoid hard-coding unresolved Host-only/Internal wording in module-facing instructions |
| Source system | Bare-metal Kali | Consistent with M00/M02/M03/M04/M06 delivery model |
| Domain | LAB-03 Active Directory domain | Current lab quick reference uses `lospollos.local` / `LOSPOLLOS` |
| DC/DNS | Reachable domain controller and DNS | Required for LDAP, BloodHound, ldapdomaindump, and NXC workflows |
| Workstation | Instructor-selected Windows workstation | Default to `heisenberg` if unspecified |
| Credential | Low-privileged domain credential | From M06 or approved fallback; do not expose secret values in evidence |
| Shell fallback | Optional controlled shell or fallback output | Required if students did not obtain a Windows shell in M06 |
| Tools | NXC, Impacket examples, ldapdomaindump, BloodHound CE, bloodhound-ce-python | Must be validated on delivered Kali build |
| Demo tools | NXC BloodHound collector and SharpHound CE | Instructor-controlled; SharpHound optional for students only if time permits |
| Fallback artifacts | ldapdomaindump and BloodHound sanitized fallback outputs | Used when live collection or import fails |

## Approved Artifact Path

Students should use module-specific folders to avoid collision with M06 and M08:

```bash
mkdir -p ~/labs/play-ground/m07/{host,nxc,impacket,ldap,bloodhound,screenshots,notes}
```

| Folder | Use |
|---|---|
| `host/` | Host enumeration output, snippets, and notes |
| `nxc/` | NXC output and summaries |
| `impacket/` | Optional Impacket demo/practice output |
| `ldap/` | ldapdomaindump output |
| `bloodhound/` | BloodHound collector archives, import notes, and screenshots |
| `screenshots/` | Approved screenshots only |
| `notes/` | Evidence record and M08 handoff note |

## Starting State

Normal starting state:

```text
M06 low-privileged domain credential
```

Supported fallback:

```text
Instructor-provided low-privileged domain credential and/or controlled Windows shell output
```

The instructor should not require students to repeat M06. The M07 opening should verify the M06 result or provide the fallback and continue into enumeration.

## Host Selection

The instructor may select either LAB-03 workstation based on the active delivery pack and M06 outcome. If no specific workstation is selected, use:

```text
heisenberg
```

The module content should refer to “selected workstation” in most places and use `heisenberg` only as the default example.

## Tool Readiness

| Tool | M07 role | Required validation |
|---|---|---|
| NXC | Required student SMB/LDAP enumeration | Credential validation, users, groups, computers, shares, policy, DC list, SID |
| Impacket | Demonstration/reference and optional selected practice | `GetADUsers`, `GetADComputers`, `lookupsid`, `smbclient`, `rpcdump`, `GetUserSPNs` enumeration-only |
| ldapdomaindump | Required student collection where stable | Output path, HTML/JSON/grep files, fallback excerpts |
| BloodHound CE | Required student import and bounded analysis | `bloodhound-start`, login, file ingest, current user node search |
| bloodhound-ce-python | Required student collector | CE-compatible output archive or JSON files |
| NXC BloodHound collector | Instructor demo | Placeholder workflow and expected output category |
| SharpHound CE | Instructor demo / optional expansion | Windows-side execution, archive retrieval, cleanup, endpoint-control behavior |

## LAB-03 Quick Reference Impact

M07 can rely on the LAB-03 quick reference for host inventory and broad lab context. However, some quick-reference sections cover M08/M10-adjacent activities such as ticket requesting, cracking, AD CS discovery, and broader local-administrator testing. During M07, those sections must be framed as awareness or later-module material unless explicitly permitted by the instructor.

A minimal quick-reference correction is appropriate where the student-facing BloodHound collector name still references legacy `bloodhound-python` instead of `bloodhound-ce-python`. Broad LAB-03 redesign remains deferred.

## Fallback Strategy

| Failure | Fallback | Required student note |
|---|---|---|
| Student lacks M06 credential | Instructor provides approved low-privileged credential | “Instructor fallback used” without secret value |
| Student lacks shell | Instructor demonstrates or provides host-output fallback | Host context is fallback, not live result |
| LDAP unstable | Use sanitized ldapdomaindump excerpts | Record live failure and fallback source |
| BloodHound CE will not start | Use instructor instance or fallback import notes | Record setup issue and fallback source |
| bloodhound-ce-python output fails | Use fallback collection/import notes | Record collector failure and limitation |
| SharpHound blocked | Stop demo and discuss endpoint control | Do not bypass; record detection/control observation |

## Reset and Cleanup

M07 is primarily read-only, but students still need a final-state check:

- preserve evidence before deleting local artifacts;
- do not modify domain objects;
- do not clean up domain state unless directed by cadre;
- close or stop local BloodHound services if the classroom standard requires it;
- do not retain credential material outside the approved evidence model;
- record unresolved lab failures for instructor follow-up.

## Stop-Work Conditions

Stop M07 activity on:

- target outside LAB-03;
- unexpected domain, host, or route;
- credential exposure in notes or chat;
- ticket requesting, ticket cracking, credential dumping, lateral movement, privilege escalation, persistence, object modification, or attack-path execution;
- SharpHound or collector detection followed by bypass attempts;
- disruptive LDAP/DNS/SMB behavior; or
- uncertainty about whether an action belongs to M07.

## Deferred LAB-03 Redesign Items

The following items should be owned by the later LAB-03 redevelopment workstream:

- resolve Host-only Adapter versus Internal Network wording;
- validate final host inventory and IP plan;
- validate account/credential model for M06-to-M07 handoff;
- validate deterministic workstation state for host enumeration;
- validate whether session/logged-on-user output can be safely made repeatable;
- update legacy BloodHound Python references;
- separate M07 enumeration guidance from M08 ticket/cracking and M10 AD CS abuse material;
- validate BloodHound CE package, collector compatibility, and import behavior on the final Kali build;
- establish version-pinned fallback artifacts for first delivery.
