---
id: EXT-001-VALIDATION
title: EXT-001 croc Validation Checklist
type: course-extension-validation-checklist
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-14
tags:
  - course-extension
  - croc
  - validation
  - cadre-only
extension: EXT-001-croc
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-001 — croc Validation Checklist

> [!danger] Cadre-only validation
> Complete this checklist before live use. Do not export this file to students.

## Readiness Checklist

- [ ] Extension purpose and optional status are understood by the delivery team.
- [ ] Use of `croc` is approved for the cohort and environment.
- [ ] Sender and receiver systems are approved.
- [ ] Transfer package contains only benign scoped files.
- [ ] Receiver identity and destination path are known.
- [ ] Transfer documentation expectations are briefed.
- [ ] Stop-work conditions are understood.

## Tool Availability Checks

Linux/macOS:

```bash
which croc
croc --version
```

Windows:

```powershell
where.exe croc
croc.exe --version
```

Portable Windows folder:

```powershell
.\croc.exe --version
Get-FileHash .\croc.exe -Algorithm SHA256
```

- [ ] Version recorded.
- [ ] Source recorded.
- [ ] Hash recorded for portable binaries.
- [ ] Installation path documented.

## Environment Checklist

- [ ] DNS behavior is understood.
- [ ] Firewall and proxy path are understood.
- [ ] Public relay use is explicitly allowed or explicitly blocked.
- [ ] Private relay host and port are approved if used.
- [ ] Relay credentials are not student-facing unless explicitly authorized.
- [ ] Monitoring team is informed if required.
- [ ] Transfer path does not leave approved scope unexpectedly.

## Private Relay Checks

If using a private relay:

```bash
ps aux | grep croc
ss -lntp | grep 9009
```

- [ ] Relay process is running.
- [ ] Required TCP ports are listening.
- [ ] Inbound access is restricted to approved source ranges where feasible.
- [ ] Relay password is stored and shared according to course policy.
- [ ] Relay logs are handled according to course policy.

## Student Export Safety Checks

- [ ] `01-student-quickstart.md` exports.
- [ ] `00-extension-overview.md` does not export.
- [ ] `02-cadre-guide.md` does not export.
- [ ] `03-validation-checklist.md` does not export.
- [ ] `scripts/**` does not export.
- [ ] Only `assets/approved-student-assets/**` exports from the asset tree.
- [ ] No real credentials, relay passwords, internal-only hostnames, public targets, or uncontrolled infrastructure references appear in the student export.

## Functional Success Criteria

- [ ] Sender can send a benign file.
- [ ] Receiver can receive the benign file.
- [ ] Hash validation succeeds.
- [ ] Folder transfer works if demonstrated.
- [ ] Private relay variant works if demonstrated.
- [ ] Local discovery is disabled with `--no-local` when required.
- [ ] Student record includes sender, receiver, filename, hash, purpose, and cleanup state.

## Failure Conditions

Stop delivery or switch to an approved fallback if:

- [ ] transfer requires unapproved public relay use;
- [ ] relay behavior is not understood;
- [ ] endpoint identity is uncertain;
- [ ] package contents cannot be reviewed;
- [ ] students attempt to transfer unapproved files;
- [ ] monitoring or policy concerns are raised; or
- [ ] the activity disrupts required module or assessment delivery.

## Cleanup Checks

- [ ] Temporary transfer archives removed or retained only under evidence policy.
- [ ] Temporary relay containers/services stopped if not required.
- [ ] Relay credentials rotated if exposed during demonstration.
- [ ] Code phrases removed from shared notes or screenshots.
- [ ] Delivery issues recorded for review.

## Final-State Validation

```text
EXT-001-croc final state: pass/fail
Validated by:
Date:
Tool version:
Relay model:
Student export inspected: yes/no
Notes:
```
