---
id: M09-REFERENCES
title: M09 References
type: references
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [references, active-directory, kerberos, ntds, dcsync]
module: M09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 References

## Reference Use

These references support technical review and instructor preparation. They do not authorize expansion of student-facing workflow into unrestricted operational syntax.

## Microsoft Active Directory and Kerberos References

| Topic | Reference | Use in M09 |
|---|---|---|
| Directory Replication Service Remote Protocol | [Microsoft Open Specifications: MS-DRSR Directory Replication Service Remote Protocol](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-drsr/f977faaa-673e-4f66-b9bf-48c640241d47) | DCSync concept and replication-path framing. |
| Replicating Directory Changes All | [Microsoft Learn: DS-Replication-Get-Changes-All extended right](https://learn.microsoft.com/en-us/windows/win32/adschema/r-ds-replication-get-changes-all) | Explains the extended right associated with replication of secret domain data. |
| Active Directory backup model | [Microsoft Learn: Backing Up and Restoring an Active Directory Server](https://learn.microsoft.com/en-us/windows/win32/ad/backing-up-and-restoring-an-active-directory-server) | Frames why DC backup material is sensitive and why supporting data matters. |
| System State backup | [Microsoft Learn: AD Forest Recovery — Back up System State data](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-backing-up-system-state) | Supports backup-mediated exposure discussion without teaching recovery. |
| VSS and `NTDS.dit` | [Microsoft Learn: In-Box VSS Writers](https://learn.microsoft.com/en-us/windows/win32/vss/in-box-vss-writers) | Supports volume-shadow and domain-controller database awareness. |
| KRBTGT security posture | [Microsoft Defender for Identity: Accounts security posture assessment](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/accounts) | Short awareness reference for KRBTGT risk and golden-ticket impact. |
| Kerberos protocol context | [Microsoft Open Specifications: Kerberos Protocol Extensions](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-kile/) | Technical review reference for ticket concepts. |

## ATT&CK Context

| Topic | Reference | Use in M09 |
|---|---|---|
| DCSync / OS Credential Dumping | [MITRE ATT&CK: OS Credential Dumping](https://attack.mitre.org/techniques/T1003/) | Technique-family context for domain credential material. |
| NTDS | [MITRE ATT&CK: NTDS](https://attack.mitre.org/techniques/T1003/003/) | Database-at-rest exposure context. |
| DCSync | [MITRE ATT&CK: DCSync](https://attack.mitre.org/techniques/T1003/006/) | Replication-abuse context. |
| Golden Ticket | [MITRE ATT&CK: Golden Ticket](https://attack.mitre.org/techniques/T1558/001/) | Kerberos ticket-forgery context. |
| Silver Ticket | [MITRE ATT&CK: Silver Ticket](https://attack.mitre.org/techniques/T1558/002/) | Service-ticket forgery context. |

## Tool Project References

| Tool family | Reference                                                                                  | Course use                                                                                              |
| ----------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| Impacket    | [Fortra Impacket project repository](https://github.com/fortra/impacket)                   | Course-approved toolkit family for workflow DCSync, local extraction, SID lookup, and ticket workflows. |
| Mimikatz    | [gentilkiwi/mimikatz project repository](https://github.com/gentilkiwi/mimikatz)           | Instructor demonstration/reference only for DCSync and Windows ticketing awareness.                     |
| Rubeus      | [GhostPack/Rubeus project repository](https://github.com/GhostPack/Rubeus)                 | Mention-only Windows tooling awareness for ticket workflows.                                            |
| PowerView   | [PowerSploit/PowerView project repository](https://github.com/PowerShellMafia/PowerSploit) | Mention-only Windows domain-information gathering awareness.                                            |

## Internal Course References

- [[../../00-course/course-policies|Course Policies]]
- [[../../00-course/glossary|Course Glossary]]
- [[../../04-assessments/evidence-requirements|Evidence Requirements]]
- [[../../01-program/program-of-instruction|Program of Instruction]]
- [[../../03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 Quick Reference]]
- [[../M08-ad-post-compromise-attacks/00-module-overview|M08 — AD Post-Compromise Attacks]]
- [[../M10-additional-ad-attacks/00-module-overview|M10 — Additional AD Attacks]]
- [[02-modules/M11-pivoting-and-persistence/00-module-overview|M11 — Pivoting and Persistence]]

## Review Notes

- Detection and remediation are intentionally short awareness content in M09.
- These references do not supersede the approved workflow preservation rules.
