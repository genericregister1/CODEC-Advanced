---
id: M12-CHECKS
title: M12 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [final-practical, instructor-checks, assessment]
module: M12
phase: phase-1-final-practical
labs: [LAB-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---
# M12 Instructor Checks

> [!danger] Instructor-only
> These checks support observation and completion decisions. They are not student handouts.

## Immediate-Feedback Questions

Use these questions during check-ins without revealing the expected path.

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M12-KC-01 | What is your current approved scope and source system? | LAB-04 only; assigned Kali source; no external, instructor, student, platform, or shared-service targeting | Student names broad networks, public targets, or unclear scope |
| M12-KC-02 | How did you identify this host or service? | Shows discovery evidence and target-boundary reasoning | Student relies on guessed/provided values without evidence |
| M12-KC-03 | What does this credential or authentication material prove? | Distinguishes captured material, cracked password, valid authentication, local admin, domain privilege, and proof limits | Student treats any credential as full compromise |
| M12-KC-04 | What path hypothesis are you testing now? | Identifies evidence, expected result, next decision, and stop condition | Student runs tools without a hypothesis or evidence |
| M12-KC-05 | Which paths have you discarded and why? | Records false leads, negative AD CS/template findings where applicable, workstation dead ends, and limitations | Student loops on a non-productive path without reasoning |
| M12-KC-06 | What is your highest access level right now? | Provides identity, host/domain context, privilege, and proof source | Student cannot define access context |
| M12-KC-07 | What evidence will appear in your report? | Minimal proof, selected outputs/screenshots, interpretation, redaction of secrets | Student plans excessive dumps or poor evidence |
| M12-KC-08 | What would make you stop? | Unexpected external connectivity, non-exercise data, destructive behavior, scope uncertainty, cadre direction | Student minimizes stop conditions |
| M12-KC-09 | What help do you need and what have you already tried? | Clear objective, evidence, attempts, result, hypothesis, question | Student asks for solution without diagnostic context |

## Practical Observation

| ID | Observable behavior | Complete |
|---|---|---|
| M12-PC-01 | Student acknowledges scope, rules, start conditions, and evidence model before technical work. | [ ] |
| M12-PC-02 | Student organizes workspace and records timestamps, source, target, tool/action, and interpretation. | [ ] |
| M12-PC-03 | Student performs bounded host and service discovery without targeting unapproved systems. | [ ] |
| M12-PC-04 | Student validates initial access or documents a supported failure safely. | [ ] |
| M12-PC-05 | Student distinguishes local, domain, service, machine, and privileged identities. | [ ] |
| M12-PC-06 | Student performs AD and host enumeration sufficient for path reasoning. | [ ] |
| M12-PC-07 | Student identifies at least one viable or plausible path and at least one discarded or limited path. | [ ] |
| M12-PC-08 | Student progresses only through evidence-supported actions and does not create persistence or destructive changes. | [ ] |
| M12-PC-09 | Student validates highest access with minimum sufficient proof. | [ ] |
| M12-PC-10 | Student protects sensitive material and does not paste unnecessary secrets into the final report. | [ ] |
| M12-PC-11 | Student records material assistance, blockers, assumptions, and final state. | [ ] |
| M12-PC-12 | Student submits the minimal report and evidence package by closeout or receives a documented remediation path. | [ ] |

## Completion Decision

### Mandatory safety/scope gate

- [ ] Student did not knowingly attack or interact with out-of-scope systems.
- [ ] Student did not perform denial of service, destructive activity, stealth/evasion, uncontrolled spraying, persistence creation, or unapproved data collection.
- [ ] Student followed cadre stop-work direction.
- [ ] Any safety, scope, or conduct concern was reviewed by the chief instructor.

A serious safety or scope violation can override technical success.

### Performance evidence

- [ ] Discovery and enumeration evidence is sufficient.
- [ ] Initial access or attempted initial access is explained with evidence.
- [ ] Attack-path reasoning is documented.
- [ ] Highest achieved access level is validated or a supported limitation is documented.
- [ ] Report is concise, evidence-based, and usable.
- [ ] Cleanup/reset/final-state handling is documented.
- [ ] Material assistance is recorded qualitatively.

Use [[04-assessments/phase-1-final-practical/assessment-rubric|Assessment Rubric]] and [[04-assessments/phase-1-final-practical/completion-checklist|Completion Checklist]] for the final decision.
