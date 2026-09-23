---
id: DOC-091
title: Improvement Backlog
type: improvement-backlog
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-04
tags: []
---
# Improvement Backlog

| ID | Source | Issue or opportunity | Owner | Priority | Status | Target release |
|---|---|---|---|---|---|---|
| IMP-001 | Initial scaffold | Validate all draft course objectives | course-owner | high | open | 1.0.0 |
| IMP-002 | M00 development | Remove remaining stale Kali-VM assumptions from LAB-02 through LAB-04 and normalize all source-system references to bare-metal Kali; LAB-01 was normalized during M02 development | lab-owner | high | open | 1.0.0 |
| IMP-003 | M00 development | Resolve LAB-02 topology and address contradictions during lab rework; M00 must remain topology-neutral until approved | lab-owner | high | open | 1.0.0 |
| IMP-004 | M00 development | Validate the complete prebuilt student Obsidian vault, core templates, attachment behavior, and cohort deployment process | course-owner | high | open | 1.0.0 |
| IMP-005 | M00 first delivery | Capture common Day 1 Linux, networking, VirtualBox, browser, Obsidian, screenshot, and service failure points after the first full delivery | chief-instructor | medium | open | post-pilot |
| IMP-006 | Evidence alignment | Revalidate the expanded evidence model during development of the complete 04-assessments package | assessment-owner | high | open | 1.0.0 |
| IMP-007 | M02 development | Revalidate delivered Kali/Windows versions and optional Raven multipart, Stunnel, pyftpdlib, Windows OpenSSH, and certutil behavior before first M02 delivery | backend operators and rangemaster | high | open | pre-pilot |
| IMP-008 | M03/LAB-02 validation | Revalidate exact Kioptrix Samba fingerprint, Searchsploit candidate titles/database state, NSE allowlist, complete-scan timing, and TCP/8080 behavior on the final classroom Kali/VirtualBox build before first delivery | backend operators and rangemaster | high | open | pre-pilot |
| IMP-009 | M05 first delivery | Validate the 45-minute M05 pacing, beginner comprehension, oral-check effectiveness, and SVG readability in the approved Obsidian and Reveal.js delivery environments | chief-instructor | medium | open | pre-pilot |
| IMP-010 | M06 development | Rehearse every M06 placeholder against the final bare-metal Kali and LAB-03 delivery build; validate LLMNR capture/cracking, SMB relay outputs, four shallow shell paths, five-minute mitm6 control, passback behavior, fallback outputs, and snapshot restoration before pilot | backend operators, rangemaster, and chief-instructor | high | open | pre-pilot |
| IMP-011 | M06/LAB-03 alignment | During the dedicated LAB-03 redevelopment workstream, document the host-only network, `10.10.10.50` Debian Samba/Winbind printer member server, `svc_printer`, LLMNR state, SMB-signing comparison state, IPv6 workflow, passback bind behavior, expected outputs, and baseline restoration without changing M06 instructional ownership | lab-owner | high | open | 1.0.0 |
| IMP-012 | M06 first delivery | Validate the 210-minute individual-execution pacing for approximately ten students, including all four shallow shell paths, passback, evidence review, and the minimal Reveal.js deck; record compression points and remediation demand | chief-instructor | medium | open | post-pilot |
| IMP-013 | M07/LAB-03 alignment | Resolve LAB-03 Host-only Adapter versus Internal Network wording during the dedicated LAB-03 redevelopment workstream; M07 uses neutral assigned isolated LAB-03 network wording until then | lab-owner | high | open | 1.0.0 |
| IMP-014 | M07 technical rehearsal | Rehearse M07 NXC, Impacket examples, ldapdomaindump, bloodhound-ce-python, BloodHound CE import, NXC BloodHound collection, SharpHound demonstration, fallback artifacts, and 180-minute pacing on the final Kali and LAB-03 build before pilot | backend operators, rangemaster, and chief-instructor | high | open | pre-pilot |

| IMP-015 | M08 development | Rehearse every M08 placeholder against the final bare-metal Kali and LAB-03 delivery build; validate pass-the-password, pass-the-hash, Impacket/NXC credential material paths, hash cracking, Kerberoasting, token impersonation, LNK workflow, Mimikatz placeholder output, fallback files, and 270-minute pacing before pilot | backend operators, rangemaster, and chief-instructor | high | open | pre-pilot |
| IMP-016 | M08/LAB-03 alignment | During the dedicated LAB-03 redevelopment workstream, document M08-specific fallback artifacts, proof-user reset, token-session preparation, LNK share/cleanup state, intentionally weakened Mimikatz baseline, and exact snapshot restoration steps without changing M08 instructional ownership | lab-owner | high | open | 1.0.0 |
| IMP-017 | M08 first delivery | Validate student comprehension of password-versus-hash-versus-token decisioning, sensitive-output handling, no-evasion boundary, and M09 handoff quality after first full delivery | chief-instructor | medium | open | post-pilot |

## M09 Domain Compromise Follow-Up

| Item | Priority | Owner | Notes |
|---|---|---|---|
| CO-10 persistence wording drift | High | TCOD | CO-10 still references persistence and restoration language from the older intent. M09 now implements controlled domain-compromise validation; persistence is moved to later boundary handling. |
| LAB-03 M09 technical rehearsal | High | Cadre | Rehearse DCSync, backup-mediated `NTDS.dit`, offline extraction, golden-ticket validation, and silver-ticket demonstration using populated non-exported values. |
| Day 5 M09/M10/M11 boundary validation | Medium | Chief instructor | Confirm that M09 stops at domain-compromise proof, M10 receives additional AD attacks, and M11 owns pivoting/session/cleanup/restoration depth. |
| M09 student-export inspection | Medium | TCOD | Inspect generated student package to confirm no cadre-only fallback content, raw secrets, or placeholder expansions are exported. |
