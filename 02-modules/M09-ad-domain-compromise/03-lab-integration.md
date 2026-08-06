---
id: M09-LAB-INTEGRATION
title: M09 LAB-03 Integration
type: lab-integration
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-06
tags: [lab-03, active-directory, domain-compromise, integration]
module: M09
labs: [LAB-03]
---

# M09 LAB-03 Integration

## Integration Purpose

M09 uses LAB-03 to demonstrate authorized domain-compromise concepts after M08 has produced the required domain context and `ehrmantraut` handoff. This file defines the module-to-lab interface. It does not rebuild LAB-03.

## Authoritative LAB-03 Context

| Item | Required M09 value |
|---|---|
| Lab | LAB-03 — Play Ground |
| Domain | `lospollos.local` |
| NetBIOS | `LOSPOLLOS` |
| Domain controller | `hermanos-dc` |
| Default DC address | `10.10.10.10` |
| Workstations | `heisenberg`, `capncook` |
| Source system | Student Kali attack host on assigned isolated LAB-03 network |
| M08 handoff account | `ehrmantraut` |
| Required `ehrmantraut` state | Effective Backup Operators and Remote Management Users membership on `hermanos-dc` |
| Default validation target | `hermanos-dc` SMB/CIFS |

Use “assigned isolated LAB-03 network” in student-facing wording until the lab network naming drift is resolved. Do not rely on “Internal Network” or “Host-only Adapter” as the sole student-facing term.

## Required Student Starting State

Students should start M09 with:

- M08 evidence and credential/material notes available;
- `ehrmantraut` preserved from M08;
- no stale Kerberos tickets in the working shell unless intentionally retained for a specific demonstration;
- no stale `NTDS.dit`, SYSTEM, hash, key, or ticket artifacts in the M09 evidence directory;
- current DNS resolution for `lospollos.local` and `hermanos-dc.lospollos.local`;
- Kerberos-compatible time synchronization; and
- instructor confirmation that M09 is authorized to begin.

## Required Services and Access

| Requirement | Purpose |
|---|---|
| AD DS and Kerberos/KDC on `hermanos-dc` | DCSync, SID lookup, Kerberos ticket validation |
| DNS on `hermanos-dc` | FQDN and domain resolution |
| SMB/CIFS on `hermanos-dc` | Controlled validation target and silver-ticket service context |
| WinRM or approved remote shell path | Backup Operators workflow where instructor authorizes it |
| File transfer method | Transfer only approved `NTDS.dit`/SYSTEM artifacts and evidence outputs |
| Impacket tooling on Kali | DCSync, local extraction, SID lookup, ticket workflow placeholders |
| Kerberos client utilities | Ticket cache observation and troubleshooting |

## Evidence Directory

Student-safe recommended path:

```bash
mkdir -p ~/labs/play-ground/m09/{dcsync,ntds,backup-operators,tickets,validation,notes,screenshots}
```

Cadre should check that students do not place raw credential dumps in general notes. The appropriate evidence record is path, context, output category, interpretation, and sensitive-handling method.

## Practical Workflow Dependencies

### DCSync

Dependency: authorized domain account or material with replication-capable rights.

Student command block remains:

```text
<PLACEHOLDER - impacket secretsdump with justdc and save to files>
```

Cadre must verify that populated values remain within LAB-03 and that output files are written to the M09 evidence root.

### Mimikatz DCSync

Dependency: instructor-controlled Windows demonstration context.

Student-facing command block remains:

```text
<PLACEHOLDER - code to use mimikatz for this>
```

Do not convert this into student execution unless a future approved revision changes the classification.

### Backup-mediated `NTDS.dit`

Dependency: `ehrmantraut` effective Backup Operators and Remote Management Users membership on `hermanos-dc`.

Student placeholder blocks:

```text
<PLACEHOLDER - CODE TO CHECK BACKUP OPERATORS OUTBOUND CONTROL>
```

```text
<PLACEHOLDER - SCRIPT FOR DISKSHADOW>
```

```text
<PLACEHOLDER - CODE FOR ROBOCOPY>
```

```text
<PLACEHOLDER - CODE FOR ROBOCOPY CONTINUED>
```

```text
<PLACEHOLDER - DOWNLOAD FILES>
```

Use [[assets/exercise-files/m09-diskshadow-template|m09-diskshadow-template]] as the student-facing typo-control asset. Cadre populate operational values only at delivery time.

### Offline extraction

Dependency: approved `NTDS.dit` and matching SYSTEM/supporting material from LAB-03.

```text
<PLACEHOLDER - impacket-secretsdump LOCAL>
```

### Golden ticket

Dependency: domain SID, approved impersonation identity, and KRBTGT material from DCSync or offline extraction.

Student placeholders remain in the student notes. Default validation uses SMB/CIFS against `hermanos-dc`.

### Silver ticket

Dependency: service-account or machine-account key material matching the service/SPN owner. M09 context is CIFS/SMB on `hermanos-dc`, with the exact SPN retained as `<PLACEHOLDER - SPN>`.

Classification: required demonstration; optional student expansion.

## Controlled Validation Target

Default M09 validation target:

```text
Kerberos-authenticated SMB/CIFS validation against hermanos-dc using the approved identity/ticket context.
```

This target is preferred because it is narrow, evidence-light, and aligned with the CIFS/SMB silver-ticket context. Remote command validation is allowed only when the instructor explicitly authorizes the placeholder workflow.

## Stop Conditions

Stop M09 execution when:

- a student targets anything outside assigned LAB-03;
- a student attempts to replace placeholders with unsupplied public examples;
- raw hashes, keys, tickets, or broad dumps are pasted into general notes;
- validation succeeds and the student attempts to continue exploration;
- pivoting, persistence, AD CS compromise, recovery, evasion, or broad lateral movement appears;
- lab state diverges from expected M09 assumptions; or
- target/service/output identity cannot be confidently attributed.

## Minimal LAB-03 Documentation Impact

Approved direct lab changes:

- Add a student-safe M09 quick-reference section to `03-labs/LAB-03-play-ground/02-quick-reference.md`.
- Add a cadre-only M09 preflight section to `03-labs/LAB-03-play-ground/03-validation-checklist.md`.

No other LAB-03 rebuild is part of M09 implementation.

## Reset and Cleanup Boundary

M09 does not teach full recovery or restoration. Cadre may direct safe lab artifact cleanup or snapshot reset according to LAB-03 operating procedure. M11 owns cleanup, restoration, session continuity, and post-exploitation final-state reasoning.

## Deferred Lab Redesign Items

Record for backlog rather than solving inside M09:

- Harmonize LAB-03 network wording between “Internal Network” and “Host-only Adapter.”
- Add a future full M09 technical rehearsal checklist with populated instructor-only command values.
- Confirm whether M10’s moved persistence content requires CO-10 text changes or a new CO-11/CO-12 mapping note.
