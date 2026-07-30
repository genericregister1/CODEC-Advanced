---
id: CHEAT-19
title: Evidence Handling, Reporting and Reset
type: shared-cheatsheet
status: draft
version: "0.1.0"
owner: course-owner
audience: [student]
export: include
last_reviewed: 2026-07-29
tags: []
---

# Evidence Handling, Reporting and Reset

## Workspace Template

```bash
mkdir -p ~/labs/<LAB_NAME>/{scans,protocols,hashes,bloodhound,pcap,loot,notes,screenshots}
```

Recommended naming:

```text
YYYYMMDD-HHMM_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Example:

```text
20260727-1030_kali_dc01_nmap_fulltcp.xml
```

## Save Command Output

```bash
<COMMAND> 2>&1 | tee <OUTPUT_FILE>
```

Nmap:

```bash
-oA scans/<NAME>
```

PowerShell transcript:

```powershell
Start-Transcript -Path C:\Temp\validation-transcript.txt
# Commands
Stop-Transcript
```

Use transcripts only where the exercise permits target-side files.

## Evidence Record

| Field | Value |
|---|---|
| Date/time |  |
| Operator |  |
| Lab/snapshot version |  |
| Source system/interface |  |
| Target |  |
| Credential context |  |
| Exact command |  |
| Raw output file |  |
| Finding |  |
| Security impact |  |
| Confidence |  |
| Reset action |  |

## Integrity

Linux:

```bash
find . -type f -print0 |
  sort -z |
  xargs -0 sha256sum > SHA256SUMS
```

Windows:

```powershell
Get-FileHash <FILE> -Algorithm SHA256
```

## Screenshots

Capture:

```text
Relevant window only
Visible target identity
Visible command/result
No unrelated personal information
No unnecessary credentials/hashes
```

Prefer text output over screenshots for searchable evidence.

## Secrets Handling

Do not commit or distribute:

```text
Cleartext passwords
NTLM hashes
Kerberos tickets
Responder captures
Secretsdump output
Private keys
Credential caches
Unredacted BloodHound data
```

Use placeholders in reusable notes:

```text
<DOMAIN>
<USER>
<PASSWORD>
<NTLM_HASH>
<DC_IP>
<TARGET>
```

## Finding Structure

```text
Title
Affected asset/object
Summary
Evidence
Technical explanation
Security impact
Preconditions
Reproduction steps
Remediation
Validation/reset status
```

## Distinguish Observations

```text
Observed fact      directly supported by evidence
Inference          logical conclusion from facts
Hypothesis         requires further validation
Exploit proof      controlled action demonstrating impact
```

## Change Log

Before modifying lab state, record:

```text
Object/file/task/service
Original value or ACL
Planned change
Purpose
Rollback command
```

## Reset Categories

### Network

- Remove temporary NAT/bridged adapters.
- Disable temporary DHCP.
- Restore static addressing.
- Stop temporary listeners.

### Files

- Remove uploaded tools.
- Delete exercise payloads and output.
- Restore original scripts/configuration.
- Clear upload/received directories.

### Windows/AD

- Remove temporary group membership.
- Restore task/service configuration.
- Restore object ACL/owner.
- Remove temporary users/groups.
- Clear extracted credentials and tickets.

### Linux

- Stop temporary servers.
- Remove temporary accounts/files.
- Restore firewall/service configuration.
- Clear course-generated logs only when the guide requires it.

### BloodHound

- Clear stale database data when a clean graph is required.
- Import a fresh collection from the restored snapshot.

## Snapshot Rules

```text
Use meaningful milestone names
Shut down cleanly before final snapshot
Record snapshot dependency/order for AD systems
Do not revert only one AD machine carelessly
Validate trust and time after restore
```

## Final Acceptance

- [ ] Evidence is complete and hashed.
- [ ] Findings distinguish fact from inference.
- [ ] Sensitive material is removed or secured.
- [ ] All modified objects/files are restored.
- [ ] Temporary services and adapters are removed.
- [ ] Clean snapshot is restored.
- [ ] Lab validation checklist passes.
