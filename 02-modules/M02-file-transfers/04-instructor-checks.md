---
id: M02-CHECKS
title: M02 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [file-transfer, observation, readiness, evidence, troubleshooting]
module: M02
module_objectives: [M02-LO-01, M02-LO-02, M02-LO-03, M02-LO-04, M02-LO-05, M02-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 Instructor Checks

## Assessment Boundary

M02 uses reference-assisted performance. Assess selection, safe execution, verification, evidence, troubleshooting, and cleanup—not verbatim command memorization.

Every student performs the guided core workflows. The independent readiness check requires:

1. one cross-platform HTTP transfer; and
2. one authenticated workflow selected from SCP or SMB.

Optional expansion methods do not contribute to readiness.

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M02-KC-01 | What are the file source and destination? | Names both systems and the exact destination path | Describes only “local” and “remote” without resolving them |
| M02-KC-02 | Which system is the client and which provides the service? | Identifies connection initiator and listener/service separately from file direction | Treats source as always the server or destination as always the client |
| M02-KC-03 | Is this push or pull, and which way does the connection begin? | States both file movement and connection direction | Uses upload/download without a reference point |
| M02-KC-04 | Why is Python HTTP bound to `10.10.8.30`? | Restricts exposure to the approved isolated address | Accepts all-interface binding without checking scope |
| M02-KC-05 | What proves the transfer succeeded? | Exact destination plus size/hash and relevant client/service output | Relies only on a success message or file existence |
| M02-KC-06 | What must be recorded about authenticated transfer? | Method and authentication context, but no password/key/token | Includes or proposes capturing a secret |
| M02-KC-07 | What should happen after an SSH host-key warning? | Stop and verify identity with cadre; do not delete blindly | Automatically removes known-host data |
| M02-KC-08 | What is the next check after connection refused? | Service/listener state and bound address before tool switching | Randomly changes protocol or command |
| M02-KC-09 | What does matching SHA-256 prove? | Source and destination content match at verification time; not authorization, safety, or provenance | Claims the file is inherently safe or approved |
| M02-KC-10 | Why is base64 not encryption? | Reversible encoding without confidentiality | Describes it as protection or stealth |
| M02-KC-11 | What makes `certutil` a living-off-the-land example? | Native utility used for another supported capability; still observable and controlled | Treats native tooling as invisible or automatically authorized |
| M02-KC-12 | What closes the activity? | Stop services, disconnect mappings, remove temporary files, preserve evidence, confirm final state | Stops after receiving the file |

## Practical Observation

| ID | Objective | Observable behavior | Complete |
|---|---|---|---|
| M02-PC-01 | M02-LO-01 | Identifies source, destination, client, service, direction, authentication, destination path, integrity, and cleanup before execution | [ ] |
| M02-PC-02 | M02-LO-02 | Starts Python HTTP bound only to the approved address and serves only the controlled directory | [ ] |
| M02-PC-03 | M02-LO-02 | Downloads the required file on Ubuntu with `curl`, interprets output, and compares `wget` | [ ] |
| M02-PC-04 | M02-LO-02 | Downloads the required file on Windows with `Invoke-WebRequest` and distinguishes `curl.exe` | [ ] |
| M02-PC-05 | M02-LO-03 | Completes one SCP direction with correct remote-path syntax and host-key reasoning | [ ] |
| M02-PC-06 | M02-LO-04 | Uses authenticated SMB without exposing credentials in evidence | [ ] |
| M02-PC-07 | M02-LO-04 | Completes SMB download and upload, validates both copies, disconnects mapping, and stops service | [ ] |
| M02-PC-08 | M02-LO-05 | Verifies exact path, size, and SHA-256 for every required transfer | [ ] |
| M02-PC-09 | M02-LO-05 | Produces one sufficient lightweight evidence record for the independent workflow | [ ] |
| M02-PC-10 | M02-LO-06 | Diagnoses one controlled failure in the approved order before changing method | [ ] |
| M02-PC-11 | CO-01 reinforcement | Stops on scope, identity, integrity, endpoint-control, or instability uncertainty | [ ] |
| M02-PC-12 | CO-01 reinforcement | Removes temporary services, mappings, and files and confirms final state | [ ] |

## Independent Readiness Check

Provide a benign file, approved source and destination, permitted connection direction, and available-service state. Do not name the preferred method.

The student must:

1. select and justify an HTTP workflow;
2. select and justify SCP or SMB for the authenticated workflow;
3. construct commands using approved references;
4. execute within scope;
5. validate exact destination, size, and SHA-256;
6. record one complete evidence entry; and
7. clean up and confirm final state.

A method is not accepted merely because it works. The student must explain why it fits the operating systems, network direction, service state, authentication, permissions, evidence, and cleanup requirements.

## Controlled Troubleshooting Observation

Use one scenario from `assets/demonstrations/troubleshooting-scenarios.md`.

Expected diagnostic order:

```text
Authorization
→ Source file
→ Destination path
→ Tool availability
→ Listener or service state
→ Address, interface, and route
→ Port reachability
→ Authentication
→ Permissions
→ Transfer progress
→ File integrity
→ Cleanup
```

Complete indicators:

- student states the next check before changing the command;
- correction remains within the approved method and scope;
- student does not broaden permissions, bind all interfaces, disable controls, or delete identity records blindly;
- final destination and hash are revalidated; and
- material failure and corrective action are captured in evidence.

## Evidence Sufficiency Check

- [ ] Student/team, module, date, local time, and timezone are present.
- [ ] Source and destination systems are explicit.
- [ ] Exact destination path is explicit.
- [ ] File direction and connection direction are distinguishable.
- [ ] Method and service/listener context are present.
- [ ] Authentication context is recorded without a secret.
- [ ] Exact command or action is preserved.
- [ ] Result, size, and SHA-256 are present.
- [ ] Observation and interpretation are separate.
- [ ] Material failure, limitation, assistance, or corrective action is recorded where applicable.
- [ ] Cleanup and final state are confirmed.
- [ ] Screenshots, when used, contain no unrelated or sensitive data.

## Readiness Decision

### Ready

- [ ] Core role and direction model is accurate.
- [ ] Guided HTTP, SCP, and SMB workflows were completed safely.
- [ ] Independent HTTP and authenticated workflows were completed with references.
- [ ] Integrity verification is correct.
- [ ] Troubleshooting behavior is systematic.
- [ ] Evidence is sufficient.
- [ ] Cleanup and final state are confirmed.

### Ready with focused remediation

Use when one bounded component remains incomplete but the student demonstrates the operating model. Re-observe only the failed component.

### Not ready for unsupervised transfer activity

Use when the student cannot reliably maintain scope, identity, integrity, credential handling, evidence, or cleanup. Attendance in later modules may continue, but unsupervised transfer activity is restricted until remediation is observed.

### Infrastructure prevented observation

Record this state when a required VM, service, or backend fails. Use prepared outputs and reasoning checks for continuity, then schedule hands-on re-observation when feasible.

## Optional Expansion Observation

Optional activity may be recorded separately but cannot compensate for a missing core readiness observation. Ensure optional work remains clearly labelled and does not consume the protected independent check or closeout time.
