---
id: M06-REFS
title: M06 References
type: references
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-04
tags: [active-directory, initial-access, references, validation]
module: M06
---

# M06 References

## Repository Authorities

| Source                                                                                      | Use in module                                                                                                         |
| ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| [[../../00-course/course-objectives\|Course objectives]]                                    | CO-07 primary objective and CO-01/CO-02 reinforcement                                                                 |
| [[../../00-course/course-policies\|Course policies]]                                        | Authorization, isolated-lab, stop-work, and professional conduct boundaries                                           |
| [[../../00-course/glossary\|Glossary]]                                                      | Active Directory, initial access, foothold, authentication, authorization, LLMNR, SMB relay, and evidence terminology |
| [[../../01-program/program-of-instruction\|Program of instruction]]                         | `P1-M06-01` and `P1-M06-LAB` duration and Day 3 placement                                                             |
| [[../../01-program/module-catalog\|Module catalog]]                                         | M06 path, duration, status, and LAB-03 relationship                                                                   |
| [[../../01-program/course-traceability-matrix\|Course traceability matrix]]                 | CO-07 traceability to M06 and downstream activity                                                                     |
| [[../../04-assessments/evidence-requirements\|Evidence requirements]]                       | Minimum sufficient evidence, raw-output handling, screenshots, and reporting discipline                               |
| [[../../04-assessments/reporting/lightweight-evidence-report\|Lightweight evidence report]] | Compact evidence-report structure                                                                                     |
| [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 quick reference]]             | Student-facing lab reference path                                                                                     |
| [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 guide]]                             | Cadre lab reference path                                                                                              |

## Technical Sources

| Source | Version or date | Use in module | Last validated |
|---|---|---|---|
| Microsoft, `[MS-LLMNRP]: Overview` — `https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-llmnrp/6806998e-034d-4c39-8398-5af8bfd52d7e` | 2024-04-23 page date observed | Defines LLMNR as Link-Local Multicast Name Resolution and supports local-link fallback explanation | 2026-08-04 |
| Microsoft, `[MS-LLMNRP]: Introduction` — `https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-llmnrp/02b1d227-d7a2-4026-9fd6-27ea5651fe85` | 2024-04-23 page date observed | Clarifies LLMNR profile and conventional DNS fallback context | 2026-08-04 |
| SpiderLabs Responder repository — `https://github.com/SpiderLabs/Responder` | Repository observed 2026-08-04 | Confirms Responder’s LLMNR/NBT-NS/mDNS poisoning role and rogue authentication-server support | 2026-08-04 |
| Hashcat example hashes — `https://hashcat.net/wiki/doku.php?id=example_hashes` | Rolling wiki | Confirms mode category used to discuss NetNTLMv2 examples without embedding full operational syntax | 2026-08-04 |
| Microsoft, `Control SMB signing behavior` — `https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing` | 2025-08-13 page date observed | Supports teaching SMB signing as a current-state validation issue rather than a memorized default | 2026-08-04 |
| Microsoft, `SMB security hardening` — `https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening` | 2024-10-25 page date observed | Supports Windows 11 24H2 / Windows Server 2025 SMB-signing default caution | 2026-08-04 |
| Fortra Impacket repository — `https://github.com/fortra/impacket` | Repository observed 2026-08-04 | Supports Impacket as the protocol/tool family for placeholder workflows | 2026-08-04 |
| Fortra Impacket `ntlmrelayx.py` example — `https://github.com/fortra/impacket/blob/master/examples/ntlmrelayx.py` | Repository observed 2026-08-04 | Supports relay tooling reference without adding unsanitized syntax | 2026-08-04 |
| Rapid7 Metasploit PsExec module documentation — `https://github.com/rapid7/metasploit-framework/blob/master/documentation/modules/exploit/windows/smb/psexec.md` | Repository observed 2026-08-04 | Supports prerequisites for the Metasploit PsExec concept | 2026-08-04 |
| Rapid7 Metasploit module database PsExec entry — `https://www.rapid7.com/db/modules/exploit/windows/smb/psexec/` | Page observed 2026-08-04 | Supports valid administrator password or hash discussion for the module concept | 2026-08-04 |
| Microsoft, `Windows Remote Management installation and configuration` — `https://learn.microsoft.com/en-us/windows/win32/winrm/installation-and-configuration-for-windows-remote-management` | Rolling Microsoft Learn page | Supports Evil-WinRM comparison as WinRM-dependent rather than a drop-in substitute | 2026-08-04 |
| mitm6 repository — `https://github.com/dirkjanm/mitm6` | Repository observed 2026-08-04 | Supports DHCPv6/DNS takeover concept and time-boxed lab-control discussion | 2026-08-04 |
| Microsoft, `Configure IPv6 for advanced users` — `https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-ipv6-in-windows` | 2026-02-12 page date observed | Supports teaching that disabling IPv6 is possible but not recommended as a blanket default | 2026-08-04 |
| Microsoft, `LDAP signing for Active Directory Domain Services` — `https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing` | 2026-01-16 page date observed | Supports LDAP signing and channel-binding mitigation discussion | 2026-08-04 |
| Microsoft, `How to configure Protected Accounts` — `https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/how-to-configure-protected-accounts` | Rolling Microsoft Learn page | Supports privileged-account protection discussion | 2026-08-04 |

## Version-Sensitive Notes

- SMB-signing defaults changed in recent Windows releases; teach validation of current target state, not memorization of a universal default.
- IPv6 and LDAP hardening guidance may evolve; revalidate defensive guidance before pilot and before release `1.0.0`.
- Tool behavior, option names, output formatting, and package locations must be validated on the delivered Kali build before first delivery.
- This module intentionally preserves placeholders. Populated command syntax and exact expected output belong to the controlled instructor command pack, not this source package.

## Placeholder Register

| Conceptual area | Placeholder |
|---|---|
| Responder help | `<PLACEHOLDER - RESPONDER HELP COMMAND>` |
| Responder run | `<PLACEHOLDER - RESPONDER RUN COMMAND>` |
| LLMNR capture output | `<PLACEHOLDER - EXPECTED OUTPUT FROM CAPTURING NTLM HASH SHOULD BE HERE>` |
| LLMNR cracking command | `<PLACEHOLDER - CODE TO CRACK CAPTURED HASH FROM RESPONDER>` |
| LLMNR cracked output | `<PLACEHOLDER - EXAMPLE OUTPUT SNIPPED OF CRACKED HASH>` |
| SMB target identification | `<PLACEHOLDER - CODE FOR NMAP TO FIND SUITABLE HOST>` |
| SMB relay Responder | `<PLACEHOLDER - CODE TO RUN APPROPRIATE RESPONDER>` |
| SMB relay tool | `<PLACEHOLDER - CODE TO RUN IMPACKET-NTLMRELAY>` |
| SMB relay expected output | `<PLACEHOLDER - OUTPUT SHOWING EXPECTED OUTPUT>` |
| SMB relay interactive | `<PLACEHOLDER - CODE TO RUN impacket-ntlmrelayx in interactive mode with output example>` |
| SMB relay interactive marker | `<PLACEHOLDER - OUTPUT EXAMPLE PART WITH Started interactive SMB client shell>` |
| SMB relay bind | `<PLACEHOLDER - CODE FOR NC BIND TO THAT CONNECTION>` |
| SMB relay bind output | `<PLACEHOLDER - EXAMPLE OUTPUT FROM BINDING, TYPE HELP, LS, etc...>` |
| SMB relay command proof | `<PLACEHOLDER - CODE FOR impacket-ntlmrelayx with -c "whoami">` |
| SMB relay command proof output | `<PLACEHOLDER - OUTPUT FOR impacket-ntlmrelayx with -c "whoami" HERE>` |
| Metasploit password | `<PLACEHOLDER - CODE FOR MSFCONSOLE, SET EXPLOIT, OPTIONS ETC. USE PASSWORD>` |
| Metasploit hash | `<PLACEHOLDER - CODE FOR MSFCONSOLE, SET EXPLOIT, OPTIONS ETC. USE HASH>` |
| Metasploit session handling | `<PLACEHOLDER - CODE TO OPEN SESSION IN METASPLOIT, LIST SESSIONS, SWITCH SESSIONS...>` |
| PsExec password | `<PLACEHOLDER - CODE FOR impacket-psexec - PASSWORD>` |
| PsExec hash | `<PLACEHOLDER - CODE FOR impacket-psexec - HASH>` |
| IPv6 relay | `<PLACEHOLDER - CODE FOR impacket-ntlmrelayx setting for MITM6>` |
| mitm6 run | `<PLACEHOLDER - CODE TO RUN MITM6>` |
| IPv6 artifact listing | `<PLACEHOLDER - CODE WITH LS FOR LOOTME DIR>` |
| IPv6 new-user output | `<PLACEHOLDER - EXAMPLE OUTPUT WITH NEW USER CREATED>` |
| Passback listener | `<PLACEHOLDER - CODE TO RUN RESPONDER>` |
| Passback output | `<PLACEHOLDER - EXAMPLE OUTPUT>` |

## Revalidation Triggers

Revalidate this module when:

- the LAB-03 host inventory, account model, printer simulation, or IP plan changes;
- the Kali build, Responder, Hashcat, Impacket, Metasploit, mitm6, or related package versions change;
- Microsoft changes SMB, NTLM, LDAP, WinRM, or IPv6 default behavior guidance;
- the course decides to populate instructor command packs inside a controlled repository path; or
- student export tooling gains content-level sanitization checks.
