---
id: M08-LABS
title: M08 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-31
tags: [lab-integration, lab-03, active-directory, credential-access]
module: M08
labs: [LAB-03]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# M08 Lab Integration

## Laboratories Used

| Lab                                                                        | Module objectives           | Student reference                                                               | Cadre reference                                                                                                                                                |
| -------------------------------------------------------------------------- | --------------------------- | ------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[../../03-labs/LAB-03-play-ground/00-lab-overview\|LAB-03 — Play Ground]] | M08-LO-01 through M08-LO-11 | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 Quick Reference]] | [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 Lab Guide]]; [[../../03-labs/LAB-03-play-ground/03-validation-checklist\|LAB-03 Validation Checklist]] |

## Integration Role

M08 uses LAB-03 after M06 and M07 have already produced a controlled credential/access context and a post-compromise enumeration record. The M08 lab relationship is therefore not initial setup, discovery, or broad enumeration. It is controlled validation of selected post-compromise attacks.

```text
M06 initial access → M07 enumeration → M08 controlled attack validation → M09 domain-compromise depth
```

## Required LAB-03 Interface

| Requirement | M08 expectation |
|---|---|
| Network | Assigned isolated LAB-03 network only. M08 uses neutral wording because LAB-03 still contains Host-only Adapter / Internal Network wording that should be resolved during lab redevelopment. |
| Domain | `lospollos.local` / `LOSPOLLOS` |
| Hosts | `hermanos-dc`, `heisenberg`, `capncook` |
| Source system | Assigned Kali attack host on the isolated LAB-03 network |
| DNS | Students can resolve LAB-03 domain and hostnames or use the approved `/etc/hosts` fallback from the quick reference |
| Starting access | Same controlled M06/M07 credential context for each student, or instructor fallback |
| Tools | NXC/NetExec, Impacket, Hashcat, Metasploit/Incognito, Responder, Mimikatz workflow material, and approved fallback artifacts |
| Evidence root | `~/labs/play-ground/m08/` |
| Reset | Snapshots or cleanup procedures ready before token, LNK, and Mimikatz sections |
| Internet | Not required during practical execution |

## Required Environmental States by Method Family

| Method family | Required state | Lab dependency | Fallback                                                |
|---|---|---|---|
| Pass the password | Approved plaintext credential works against at least one LAB-03 host/service | M06/M07 credential path and target reachability | Instructor fallback credential and output               |
| Pass the hash | Approved NT hash material exists or can be derived in lab | Secretsdump/NXC path and local/domain account relationships | Prepared hash material and expected NXC/Impacket output |
| SAM/LSA/LSASS observation | Host allows instructor-directed credential-output category demonstration | `heisenberg` or other designated host state | Sanitized output snippets                               |
| Hash cracking | Lab-generated hash material and cracking tool available | Hashcat/wordlist state | Prepared fallback hash file and result                  |
| Kerberoasting | SPN-backed service account exists and can produce ticket material | Domain account, DC reachability, service-account condition | Prepared Kerberoast hash and cracked/fallback result    |
| Token impersonation | Controlled user/session condition exists on assigned host | Domain-admin session condition and Metasploit/Incognito path | Instructor demonstration output and reset path          |
| LNK attack | Approved share/location and controlled trigger are available | Share write/access condition and listener timing | Instructor demonstration output                         |
| GPP `cPassword` | Awareness only | No live vulnerable artifact required | Conceptual explanation                                  |
| Mimikatz | Intentionally weakened Windows lab condition and approved transfer/use workflow | `capncook` or instructor-designated host | Output summary and instructor demonstration             |

## Instructor Setup

Before delivery:

1. Validate LAB-03 power state and connectivity.
2. Confirm no external route is present unless specifically required by local delivery operations.
3. Confirm the M06/M07 controlled credential context.
4. Confirm fallback credentials and artifacts are available.
5. Confirm required tools are installed or staged on the student Kali environment.
6. Confirm Windows host state for token impersonation.
7. Confirm share and trigger condition for LNK workflow.
8. Confirm Mimikatz lab baseline and transfer path.
9. Confirm snapshots or manual reset procedure.
10. Confirm evidence root convention with students.

Evidence folders:

```bash
mkdir -p ~/labs/play-ground/m08/{pass-attacks,hashes,kerberoast,tokens,lnk,mimikatz,screenshots,notes}
```

## Student Prerequisites

Students must be able to:

- state the approved source and targets;
- distinguish local and domain identities;
- use NXC and Impacket syntax patterns from earlier modules and instructor direction;
- save evidence under the approved folder structure;
- avoid unnecessary credential exposure;
- stop when a result crosses the M09 boundary.

## Expected Evidence

| Evidence category | Minimum acceptable evidence                                                                                                     |
|---|---|
| Starting context | Source, domain, target set, credential/material category, evidence root                                                         |
| Pass-the-password | NXC result with interpretation of authentication and `Pwn3d!` where present                                                     |
| Pass-the-hash | Hash-use result with account/host/protocol interpretation                                                                       |
| Credential storage | SAM/LSA/LSASS category explanation and evidence path                                                                            |
| Dumping/cracking | Dump output category, hash file reference, cracking result or controlled failure                                                |
| Kerberoasting | SPN/account result, ticket/hash artifact, cracking/fallback result, privilege impact                                            |
| Token impersonation | Token presence, impersonated context, `ehrmantraut` Backup Operators proof, M09 handoff/reset note                              |
| LNK | Artifact location, listener timing, trigger timing, capture or controlled absence, cleanup                                      |
| GPP `cPassword` | Awareness note only                                                                                                             |
| Mimikatz | Output summary and no-evasion note                                                                                              |
| M09 handoff | Current material, validated outcomes, `ehrmantraut` Backup Operators state, evidence paths, unresolved question, cleanup status |

## Reset and Cleanup

Reset or cleanup is mandatory after high-impact or artifact-generating sections.

| Area | Reset expectation |
|---|---|
| Pass attacks | No persistent change expected; stop listeners or sessions as directed |
| Dumping/cracking | Store only approved artifacts; remove temporary scratch files if directed |
| Kerberoasting | Keep ticket/hash artifact only in approved evidence path |
| Token impersonation | Preserve `ehrmantraut` Backup Operators membership for M09 if continuing; otherwise remove proof account/group membership or restore snapshot as directed |
| LNK | Remove shortcut artifact from share and stop listener |
| Mimikatz | Remove copied tooling where required or restore snapshot |
| Evidence | Preserve sufficient evidence before cleanup |

## Alternative Activity

If LAB-03 is unavailable, do not substitute public targets or uncontrolled virtual machines. Use instructor-provided sanitized output packs to conduct:

1. method-selection discussion;
2. output interpretation;
3. evidence table completion;
4. mitigation mapping; and
5. M09 handoff drafting.

Record the substitution as remediation. The affected students must complete hands-on execution later only if the cohort plan requires practical validation.
