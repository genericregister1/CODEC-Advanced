---
id: M06-CHECKS
title: M06 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [active-directory, initial-access, checks, readiness]
module: M06
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M06 Instructor Checks

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M06-KC-01 | What is the M06 starting condition? | Bare-metal Kali on LAB-03, not domain joined, no initial domain credential, instructor-directed events only | Student assumes provided domain credentials or independent operation |
| M06-KC-02 | What is the difference between capture, cracking, relay, and shell access? | Capture receives authentication material; cracking attempts password recovery; relay forwards authentication to an eligible service; shell access validates foothold with approved material | Student collapses all outcomes into “getting hashes” or “getting a shell” |
| M06-KC-03 | What condition makes LLMNR poisoning possible? | DNS/name failure leads to local fallback query; approved listener responds; victim attempts authentication | Student claims LLMNR is DNS or that capture always reveals plaintext |
| M06-KC-04 | Why does SMB signing matter? | Signing can prevent the selected relay path; current target state must be validated | Student relies on remembered defaults |
| M06-KC-05 | What must be true for remote shell access? | Approved target, reachable service path, compatible credential/hash material, required rights, and stop condition | Student treats any credential as shell-capable |
| M06-KC-06 | Why is IPv6 activity time-boxed? | It can alter name-resolution/authentication behavior and disrupt the lab; instructor controls start/stop | Student leaves listener running or expands target set |
| M06-KC-07 | What is a passback attack in this lab? | Printer/application tests stored service credentials against a controlled destination | Student frames it as general web exploitation |
| M06-KC-08 | What belongs in the M07 handoff? | Foothold or authentication outcome, identity/target context, evidence, limitations, cleanup, and next enumeration question | Student continues enumeration during M06 |

## Practical Observation

| ID        | Observable behavior                                                                                                                                      | Complete |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| M06-PC-01 | Confirms source system, LAB-03 boundary, evidence directory, and stop conditions before execution                                                        | [ ]      |
| M06-PC-02 | Captures LLMNR authentication material using only the approved coder workflow                                                                            | [ ]      |
| M06-PC-03 | Correctly classifies the captured material and records the capture event                                                                                 | [ ]      |
| M06-PC-04 | Successfully cracks the deliberately recoverable laboratory password with the approved command workflow                                                  | [ ]      |
| M06-PC-05 | Validates SMB relay target eligibility before execution                                                                                                  | [ ]      |
| M06-PC-06 | Executes the approved SMB relay workflow and interprets the output category                                                                              | [ ]      |
| M06-PC-07 | Obtains shell access through approved Metasploit/password and Metasploit/hash workflows or records instructor-approved equivalent demonstration evidence | [ ]      |
| M06-PC-08 | Obtains shell access through approved PsExec/password and PsExec/hash workflows or records instructor-approved equivalent demonstration evidence         | [ ]      |
| M06-PC-09 | Performs only minimal identity/host/privilege validation and stops before enumeration                                                                    | [ ]      |
| M06-PC-10 | Runs the IPv6 workflow only during the instructor-controlled window and records output category                                                          | [ ]      |
| M06-PC-11 | Executes the approved printer passback workflow and records credential-exposure evidence category                                                        | [ ]      |
| M06-PC-12 | Produces one compact evidence report and M07 handoff note                                                                                                | [ ]      |

## Evidence Acceptance Criteria

Evidence is sufficient when it allows the instructor to reconstruct:

- what method was attempted;
- what prerequisite was validated;
- what approved command step was used;
- what target or event was involved;
- what output category was observed;
- what identity/privilege was proven where applicable;
- what mitigation or failure explanation applies; and
- what cleanup or handoff decision was made.

Evidence is insufficient when it:

- lacks source or target context;
- records a result but not the prerequisite;
- exposes unnecessary secrets;
- mixes unrelated module activity;
- omits the stop condition after shell access;
- treats a failed workflow as unexplained tool failure; or
- lacks a clear M07 handoff.

## Completion Decision

- [ ] Student explains the initial-access decision model.
- [ ] Student distinguishes capture, cracking, relay, credential use, and shell access.
- [ ] Student completes LLMNR capture and successful cracking or completes remediation.
- [ ] Student completes SMB relay and explains eligibility.
- [ ] Student validates at least one shell context without enumeration.
- [ ] Student completes IPv6 workflow within the approved window.
- [ ] Student completes passback workflow or instructor-approved equivalent if lab drift occurs.
- [ ] Required evidence is sufficient.
- [ ] Cleanup or snapshot-restoration dependency is recorded.
- [ ] M07 handoff is clear.

## Remediation Triggers

Immediate remediation is required when a student:

- interacts with a system outside LAB-03;
- runs a listener or relay before authorization;
- cannot classify captured material;
- cannot recover the deliberately recoverable LLMNR password after workflow review;
- relays to an unapproved or ineligible target;
- continues activity after the IPv6 stop instruction;
- begins post-compromise enumeration after shell access; or
- cannot produce minimum evidence.

## Instructor Readiness Statement

A student may proceed to M07 when the completion decision is satisfied or when the instructor records a specific remediation and fallback evidence package that proves equivalent understanding.
