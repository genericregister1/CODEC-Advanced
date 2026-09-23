---
id: M08-REFS
title: M08 References
type: references
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-31
tags: [references, active-directory, windows-authentication, credential-access]
module: M08
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# M08 References

## Repository Sources

| Source                                                                                                                                                      | Use in module                                                                         | Last validated |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | -------------- |
| [[../../00-course/course-policies\|Course Policies]]                                                                                                        | Authorization, stop-work, restricted activity, evasion exclusion, credential handling | 2026-08-31     |
| [[../../00-course/course-objectives#CO-09 — Active Directory Post-Compromise Attacks\|CO-09]]                                                               | Primary objective statement and standard                                              | 2026-08-31     |
| [[../../01-program/program-of-instruction#Day 04 — M07 AD Post-Compromise Enumeration and M08 AD Post-Compromise Attacks\|Program of Instruction — Day 04]] | Authoritative M08 duration and POI allocation                                         | 2026-08-31     |
| [[../../01-program/module-sequence\|Module Sequence]]                                                                                                       | M07 → M08 → M09 dependency                                                            | 2026-08-31     |
| [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 Quick Reference]]                                                                             | Student-safe LAB-03 syntax, scope, evidence, and quick-reference patterns             | 2026-08-31     |
| [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 Lab Guide]]                                                                                         | Cadre-only environment, credentials, host roles, and setup assumptions                | 2026-08-31     |
| [[../../04-assessments/evidence-requirements\|Evidence Requirements]]                                                                                       | Minimum sufficient evidence and sensitive material handling                           | 2026-08-31     |

## External Technical References

| Source | Version or date | Use in module | Last validated |
|---|---|---|---|
| Microsoft Learn — Credentials Processes in Windows Authentication | Current Microsoft Learn page; crawled/reviewed 2026-08-05 | SAM, LSA, LSASS, Windows credential-process terminology | 2026-08-05 |
| Microsoft Learn — Cached and Stored Credentials Technical Overview | Windows Server 2012 R2/2012 technical overview | Local SAM and LSASS credential-storage background | 2026-08-05 |
| Microsoft Support — MS14-025: Vulnerability in Group Policy Preferences could allow elevation of privilege | 2014 security update article | GPP `cPassword` historical context and cleanup framing | 2026-08-05 |
| Microsoft Security Response Center — MS14-025: An Update for Group Policy Preferences | 2014 MSRC blog | GPP `cPassword` risk context and remediation awareness | 2026-08-05 |
| Microsoft Learn — Manage Group Managed Service Accounts | Current Microsoft Learn page; reviewed 2026-08-05 | Light Kerberoasting mitigation context and managed service-account awareness | 2026-08-05 |
| Fortra Impacket GitHub project | Current project repository | Impacket family reference for secretsdump and GetUserSPNs context | 2026-08-05 |
| Hashcat documentation and Kali hashcat package help | Current documentation/package help | Hash-mode and usage reference for password-cracking discussion | 2026-08-05 |
| Metasploit Framework documentation | Current documentation | Incognito/token impersonation extension context | 2026-08-05 |
| Benjamin Delpy Mimikatz project material | Current project reference | Mimikatz module-family and capability-bucket context | 2026-08-05 |
| NetExec documentation/project material | Current project reference | NXC/NetExec tool-family and database/module awareness | 2026-08-05 |

## Version-Sensitive Notes

- NXC/NetExec output strings and module names can change. Rehearse commands and update screenshots before pilot delivery.
- Impacket command wrappers can vary by Kali version and package source. Validate whether tools are exposed as `impacket-*` wrappers or Python example scripts in the final build.
- Hashcat modes must match the material being cracked. The course placeholder for NTLM material must be validated against the exact lab output before pilot.
- Metasploit/Incognito behavior depends on session type, architecture, privilege, and target state. Rehearse the token condition immediately before delivery.
- Mimikatz execution depends on the intentionally weakened LAB-03 baseline. Do not add bypass/evasion content if the tool is detected; use fallback output and record the limitation.
- GPP `cPassword` is reference-only in M08 and does not require a live vulnerable artifact.

## Reference Boundary

External references support terminology, tool identification, and defensive framing. They do not authorize expansion of authorized workflows into complete operational syntax, addition of out-of-scope techniques, or activity outside LAB-03.
