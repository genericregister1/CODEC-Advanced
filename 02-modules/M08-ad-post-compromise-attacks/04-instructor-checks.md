---
id: M08-CHECKS
title: M08 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-31
tags: [instructor-checks, active-directory, post-compromise]
module: M08
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# M08 Instructor Checks

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M08-KC-01 | What changes between M07 and M08? | M07 collects and interprets post-compromise evidence; M08 executes approved attack validation based on that evidence. | Student treats enumeration output as permission for unrestricted execution. |
| M08-KC-02 | What does `Pwn3d!` mean in NXC SMB output? | Administrative-level access indicator for the observed host/protocol/account context. | Student says it means full domain compromise. |
| M08-KC-03 | Why can pass-the-hash work without cracking a password? | NTLM can use NT hash material to calculate the authentication response; plaintext is not always required. | Student thinks the hash must first become plaintext. |
| M08-KC-04 | What are SAM, LSA, and LSASS? | Local account store; security decision/policy authority; process hosting LSA and active logon-session state. | Student treats all three as one password file. |
| M08-KC-05 | What is the minimum evidence for a hash-cracking result? | Hash/material category, input file, mode/type as directed, result or failure, and interpretation without unnecessary secret exposure. | Student copies broad secrets into notes without purpose. |
| M08-KC-06 | Why is a service account with an SPN Kerberoastable? | Authenticated users can request service-ticket material for SPN-backed accounts; offline cracking may succeed if password is weak. | Student says Kerberoasting requires Domain Admin. |
| M08-KC-07 | Why does token impersonation depend on session state? | Token availability depends on host access, privileges, and whether the user/session remains present. | Student expects tokens to exist after sign-out or on any host. |
| M08-KC-08 | What must happen for the LNK workflow to produce a capture? | Artifact placement, listener readiness, and controlled trigger interaction. | Student thinks the file captures without interaction. |
| M08-KC-09 | Why is GPP `cPassword` awareness still included? | Old SYSVOL XML artifacts may remain; finding is historically old but still relevant to recognize. | Student expects live decryption practice in M08. |
| M08-KC-10 | Why is Mimikatz not a bypass/evasion lesson? | Lab is intentionally weakened; tool sensitivity and detection are discussed, but evasion/obfuscation are excluded. | Student asks to mutate, hide, or bypass detection. |
| M08-KC-11 | What belongs in the M09 handoff? | Validated material, technique outcomes, evidence paths, limitations, mitigation notes, and next domain-compromise question. | Student attempts M09 actions before handoff. |

## Practical Observation Checklist

| ID | Observable behavior                                                                                                   | Complete |
|---|---|---|
| M08-PC-01 | Student states approved source system, target scope, credential/material context, and evidence root before execution. | [ ] |
| M08-PC-02 | Student creates `~/labs/play-ground/m08/` folder structure.                                                           | [ ] |
| M08-PC-03 | Student executes pass-the-password workflow only against approved LAB-03 targets.                                     | [ ] |
| M08-PC-04 | Student interprets NXC authentication and `Pwn3d!` output accurately.                                                 | [ ] |
| M08-PC-05 | Student executes pass-the-hash workflow with approved material and records limitations.                               | [ ] |
| M08-PC-06 | Student distinguishes local and domain identity during credential testing.                                            | [ ] |
| M08-PC-07 | Student observes SAM/LSA/LSASS output categories without overcollecting secrets.                                      | [ ] |
| M08-PC-08 | Student completes hash-dumping/cracking workflow or uses fallback with remediation noted.                             | [ ] |
| M08-PC-09 | Student completes Kerberoasting request/crack/fallback workflow and records service-account impact.                   | [ ] |
| M08-PC-10 | Student follows token impersonation workflow, validates context, and records reset status.                            | [ ] |
| M08-PC-11 | Student completes LNK workflow with controlled trigger and cleanup.                                                   | [ ] |
| M08-PC-12 | Student answers GPP `cPassword` awareness check.                                                                      | [ ] |
| M08-PC-13 | Student follows Mimikatz workflow and records no-evasion boundary.                                                    | [ ] |
| M08-PC-14 | Student prepares a bounded M09 handoff note.                                                                          | [ ] |
| M08-PC-15 | Student preserves evidence without unnecessary credential exposure.                                                   | [ ] |

## Method Classification Record

| Method family | Delivery classification                     | Completion expectation                                                                                       |
|---|---|---|
| M06/M07 handoff and M08 boundary | Required core                               | Student can state context and boundary.                                                                      |
| Pass-the-password | Required core                               | Student executes.                                                                                            |
| Pass-the-hash | Required core                               | Student executes.                                                                                            |
| NXC `Pwn3d!` interpretation | Required core                               | Student explains accurately.                                                                                 |
| Impacket/NXC comparison | Required core                               | Student uses both at directed depth.                                                                         |
| NetExec database awareness | Required demonstration                      | Instructor shows; student interprets.                                                                        |
| Windows credential storage and process context | Required core                               | Student explains SAM/LSA/LSASS at beginner level.                                                            |
| secretsdump/NXC credential material workflow | Required core                               | Student follows instructor-directed path.                                                                    |
| Hash cracking | Required core                               | Student uses lab-generated or fallback material.                                                             |
| Kerberoasting | Required core                               | Student executes.                                                                                            |
| Token impersonation | Required core                               | Student follows Metasploit/Incognito path.                                                                   |
| Backup Operators proof via `ehrmantraut` | Required bounded proof                      | Instructor leads; students may follow in isolated labs; preserve for M09 if continuing or reset as directed. |
| LNK file attack | Required core                               | Student executes controlled trigger workflow.                                                                |
| NXC Slinky | Required demonstration / optional expansion | Reference if behind schedule; demonstrate if time permits.                                                   |
| GPP `cPassword` | Reference only                              | Awareness check only.                                                                                        |
| Mimikatz | Required core with codeblocks               | Student follows authorized workflow; output minimized.                                                       |
| AV/EDR bypass, stealth, obfuscation | Excluded                                    | Stop and redirect if requested.                                                                              |
| Domain-compromise depth | Excluded from M08                           | Handoff to M09.                                                                                              |

## Completion Decision

- [ ] Student explains the M08 post-compromise decision model.
- [ ] Student identifies the approved LAB-03 context before execution.
- [ ] Student completes pass-the-password and pass-the-hash workflows or supported fallback.
- [ ] Student explains SAM, LSA, LSASS, and sensitive-output handling.
- [ ] Student completes hash dumping/cracking workflow or supported fallback.
- [ ] Student completes Kerberoasting workflow and interprets impact.
- [ ] Student completes token impersonation workflow and reset note.
- [ ] Student completes controlled LNK workflow and cleanup.
- [ ] Student answers GPP `cPassword` awareness check.
- [ ] Student completes Mimikatz workflow and no-evasion check.
- [ ] Required evidence is organized under `~/labs/play-ground/m08/`.
- [ ] M09 handoff note is complete and includes the `ehrmantraut` Backup Operators state when created or validated.
- [ ] Remediation is complete or recorded.

## Remediation Guidance

| Issue | Instructor response                                                                               |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Student lacks M06/M07 credential context | Provide fallback and record remediation.                                                          |
| Tool syntax failure | Return to student-safe syntax pattern and approved flow; do not improvise public-target examples. |
| Hash cracking fails | Confirm hash type/input; use fallback file if directed.                                           |
| Token not present | Recreate controlled session condition or use instructor fallback output.                          |
| LNK capture fails | Check listener timing, artifact placement, trigger, and target. Use fallback output if needed.    |
| Mimikatz blocked | Explain detection expectation; do not bypass. Use instructor fallback output if required.         |
| Student overcollects secrets | Stop the activity, minimize record, and restate evidence policy.                                  |
| Student crosses into M09 | Stop, record boundary issue, and convert result into handoff note.                                |

## Readiness Gate for M09

Approve M09 transition only when the student can state:

1. what material or access was validated;
2. what privilege or impact was proven;
3. what evidence supports that result;
4. what was not proven;
5. what cleanup or reset occurred; and
6. whether `ehrmantraut` Backup Operators membership is preserved for M09 or reset;
7. what controlled domain-compromise question M09 should answer next.
