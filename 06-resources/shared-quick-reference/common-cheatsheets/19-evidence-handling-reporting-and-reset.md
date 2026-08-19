---
id: CHEAT-19
title: Evidence Handling, Reporting and Reset
type: shared-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-19
tags: [evidence, reporting, reset, traceability]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# Evidence Handling, Reporting and Reset

## Workspace Template

Adapt the root to the approved cohort evidence location:

```bash
mkdir -p ~/labs/<LAB_NAME>/{scans,protocols,hashes,bloodhound,pcap,loot,notes,screenshots,reports}
```

Recommended naming:

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Example:

```text
03-08-2026_10-30_kali-dc01_nmap_fulltcp.xml
```

Organize by module or lab first, then timestamp individual artifacts.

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

Use transcripts only where the activity permits target-side files.

## Evidence Record

| Field | Value |
|---|---|
| Student/team |  |
| Module/activity |  |
| Date and local time |  |
| Lab/snapshot version |  |
| Source system/interface |  |
| Approved target/context |  |
| Objective |  |
| Credential context, when relevant |  |
| Exact command/action |  |
| Raw output file |  |
| Observation |  |
| Hypothesis, when relevant |  |
| Interpretation |  |
| Result/finding |  |
| Security impact, when relevant |  |
| Limitation/uncertainty |  |
| Corrective action/next step |  |
| Material assistance, when relevant |  |
| Reset/final state, when required |  |

## Preserve Raw Output

Do not edit raw output to improve readability or insert handling markings. In a report, an irrelevant omitted section may be represented as:

```text
<SNIP>
```

Keep the complete original separately.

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

Use integrity hashes when directed or when evidence transfer, handover, or later validation requires them.

## Screenshots

Capture:

```text
Relevant region or window only
Visible target/system context where required
Visible result or state
No unrelated personal information
No unnecessary credentials or hashes
```

Prefer text output over screenshots for exact searchable evidence. Use screenshots for GUI state, spatial context, or transient conditions. Use PNG for text-heavy captures. Annotate only a copy and preserve the original where integrity matters.

## Handling Marking

Formal reports and the containing evidence package use:

```text
CODEC Advanced — Controlled Training Material
```

Raw tool output remains unchanged.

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

## Distinguish Observations

```text
Observation       directly supported by evidence
Hypothesis        possible explanation requiring validation
Interpretation    meaning assigned in the activity context
Result/finding    what has or has not been established
Limitation        what remains uncertain or untested
Exploit proof     controlled action demonstrating impact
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
Limitation
Validation/reset status
```

## Change Log

Before modifying lab state, record:

```text
Object/file/task/service
Original value or ACL
Planned change
Purpose
Rollback command or reset method
```

## Reset Categories

### Network

- Remove temporary NAT/bridged adapters only when the activity authorized their creation.
- Disable temporary DHCP when directed.
- Restore approved addressing and routes.
- Stop temporary listeners.

### Files

- Remove uploaded tools and exercise payloads when required.
- Secure or delete sensitive output according to course policy.
- Restore original scripts or configuration.
- Clear approved upload/received directories.

### Windows/AD

- Remove temporary group membership.
- Restore task/service configuration.
- Restore object ACL/owner.
- Remove temporary users/groups.
- Clear extracted credentials and tickets.

### Linux

- Stop temporary servers/listeners.
- Remove temporary accounts/files when the activity created them.
- Restore approved firewall/service configuration.
- Do not clear system logs unless the guide specifically requires it.

### BloodHound

- Clear stale database data when a clean graph is required.
- Import a fresh collection from the restored snapshot.

## Snapshot Rules

```text
Use only instructor-approved snapshot names and sequence
Shut down cleanly before a directed snapshot
Record snapshot dependency/order for AD systems
Do not revert only one AD machine carelessly
Validate trust and time after restore
Students do not create, delete, or rename snapshots unless assigned
```

## Final Acceptance

- [ ] Evidence is minimum sufficient and traceable.
- [ ] Raw output is preserved.
- [ ] Findings distinguish observation, hypothesis, interpretation, and result.
- [ ] Sensitive material is removed or secured.
- [ ] Required modified objects/files are restored.
- [ ] Temporary services, listeners, routes, and adapters are closed or restored.
- [ ] Snapshot/reset direction is complete.
- [ ] Limitations and material assistance are recorded where relevant.
- [ ] The required final state is confirmed.
