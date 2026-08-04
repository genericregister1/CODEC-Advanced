---
id: M06-LABS
title: M06 Lab Integration
type: lab-integration
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-04
tags: [lab-03, active-directory, initial-access]
module: M06
labs: [LAB-03]
---

# M06 Lab Integration

## Laboratories Used

| Lab                  | Module objectives           | Student reference                                                               | Cadre reference                                                                                                                                            |
| -------------------- | --------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| LAB-03 — Play Ground | M06-LO-01 through M06-LO-06 | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 quick reference]] | [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 guide]]; [[../../03-labs/LAB-03-play-ground/03-validation-checklist\|LAB-03 validation checklist]] |

M06 does not redefine the LAB-03 infrastructure. LAB-03 supports M06; the module defines the instructional interface that the lab must satisfy.

## Required LAB-03 Interface

| Requirement | M06 dependency | Validation owner |
|---|---|---|
| Host-only isolated network | All techniques remain locally scoped | Backend operators / rangemaster |
| No Internet access during course lab operation | Prevents external interaction and uncontrolled tooling updates | Backend operators |
| Bare-metal Kali source system | Course-wide source model | Instructor and student visual confirmation |
| `lospollos.local` domain | AD context for all M06 techniques | Backend operators |
| `hermanos-dc` domain controller | DNS, LDAP, and domain authentication context | Backend operators |
| `heisenberg` workstation | Directed authentication trigger source | Backend operators |
| `capncook` workstation | Relay and shell target state | Backend operators |
| `10.10.10.50` printer simulation | Passback workflow | Backend operators |
| Debian Samba/Winbind printer membership | Passback identity and service-account context | Backend operators |
| LLMNR enabled | LLMNR poisoning practical | Backend operators |
| NBT-NS available only as awareness unless directed | Avoids beginner confusion | Instructor |
| SMB signing state known and suitable on designated target | SMB relay practical | Backend operators |
| Required account-rights relationships | Relay and shell-access practicals | Backend operators |
| Local administrator password reuse lab condition | Hash-based shell demonstration | Backend operators |
| IPv6 state supports mitm6 workflow | IPv6 practical | Backend operators |
| Printer LDAP simple bind is intentionally unencrypted | Passback practical | Backend operators |
| Baseline snapshot available | End-of-day or controlled-break restoration | Backend operators |

## Student Starting State

Students begin with:

- bare-metal Kali connected to the approved LAB-03 host-only network;
- no domain credentials;
- no Internet access;
- local evidence directory prepared; and
- instructor direction for each trigger event.

Students must not perform independent target discovery beyond the exact M06 instruction. The module is a technique showcase and decision model, not a full autonomous attack chain.

## Instructor Setup Checks

Before the block:

- [ ] Confirm each student LAB-03 VM set can boot from the baseline snapshot.
- [ ] Confirm the host-only network is the assigned LAB-03 network.
- [ ] Confirm Kali reaches only the expected LAB-03 address space.
- [ ] Confirm `hermanos-dc`, `heisenberg`, `capncook`, and the printer simulation are reachable as expected.
- [ ] Confirm LLMNR trigger behavior.
- [ ] Confirm SMB relay target eligibility and signing state.
- [ ] Confirm required local-administrator relationships for relay and shell exercises.
- [ ] Confirm the IPv6/mitm6 workflow works and can be stopped cleanly.
- [ ] Confirm printer web interface and LDAP passback behavior.
- [ ] Confirm fallback outputs are staged for every technique family.

## Technique-Specific Lab Expectations

### LLMNR poisoning

- LLMNR remains enabled in the normal LAB-03 state.
- The instructor triggers authentication through a directed workstation event.
- Students capture NetNTLMv2-style challenge-response material.
- The lab password is recoverable with the approved workflow and wordlist.

### SMB relay

- `heisenberg` and `capncook` provide the primary source/target relationship.
- `capncook` is the designated relay-eligible workstation target.
- At least one comparison state should allow the instructor to explain why signing or rights can prevent the expected outcome.
- Normal student output includes the relay result defined by the instructor pack. Command proof is prioritized if time compresses the branch.

### Shell access

- Metasploit password, Metasploit hash, PsExec password, and PsExec hash paths are all relevant M06 shallow workflows.
- Students validate only identity, host, and privilege context.
- Students stop before enumeration.

### IPv6

- Each student has a separate local lab, so cross-student collision is not expected.
- The instructor opens and closes the window, normally five minutes or less.
- The lab may demonstrate domain modification; backend operators restore baseline snapshots at end of day or during a controlled break if M06 is not the final Day 3 block.
- Directory-output analysis is deferred to M07.

### Passback

- Printer simulation uses `10.10.10.50:8080`.
- The VM is Debian-based and domain joined as a Samba/Winbind member server.
- `svc_printer` is the relevant service identity.
- The lab intentionally exposes unencrypted LDAP simple-bind behavior when the test-bind action is directed.
- Students use only the approved printer setting and do not conduct broader web or device testing.

## Expected Evidence

| Method | Minimum evidence |
|---|---|
| LLMNR capture | interface/source context, trigger event, captured-material classification, output reference |
| Cracking | input material category, mode/category rationale, successful recovered lab password evidence, output reference |
| SMB relay | target eligibility, signing/rights reasoning, relay result, output reference |
| Shell access | method and credential form, target, account context, host context, minimal validation, stop statement |
| IPv6 | start/stop time, relay/mitm6 output category, artifact reference, cleanup or snapshot status |
| Passback | printer context, listener output category, test-bind event, mitigation note |
| Strategy | selected method order, prerequisite reasoning, evidence and stop conditions, M07 handoff |

## Reset and Troubleshooting

M06 techniques are separate initial-access showcases, not a progressive exploit chain. Do not create per-technique snapshots. Use the LAB-03 baseline snapshot when restoration is required.

Normal reset control:

- stop directed listeners and relay processes when instructed;
- close shells after minimal validation;
- stop IPv6 activity at the end of the time window;
- do not continue to M07-style enumeration;
- backend operators restore baseline snapshots at end of day; and
- if M06 is not the final Day 3 block, backend operators restore during a controlled break.

## Alternative Activity

If a live technique fails due to lab drift, use the prepared fallback output for that method and require the student to complete:

1. prerequisite identification;
2. expected output classification;
3. failure hypothesis;
4. evidence entry; and
5. mitigation explanation.

Fallback does not replace remediation for a student who targeted the wrong system, ignored stop conditions, or cannot classify the method.

## Deferred LAB-03 Work

Do not alter LAB-03 files during this M06 content package. Record any implementation defects through the improvement backlog and backend operator validation process.

Deferred validation items:

- final technical rehearsal of every M06 placeholder against the delivery LAB-03 image;
- confirmation of printer passback reset behavior;
- confirmation of IPv6 stop and snapshot restoration timing;
- confirmation that `10.10.10.50` is documented in the future LAB-03 build/release package;
- confirmation that all expected outputs match the instructor command pack; and
- update LAB-03 documentation during the dedicated LAB-03 redevelopment workstream.
