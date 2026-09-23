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

- [x] Extension purpose and optional status are understood by the delivery team.
- [x] Use of `croc` is approved for the cohort and environment.
- [x] Sender and receiver systems are approved.
- [x] Transfer package contains only benign scoped files.
- [x] Receiver identity and destination path are known.
- [x] Transfer documentation expectations are briefed.
- [x] Stop-work conditions are understood.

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

- [x] Version recorded.
- [x] Source recorded.
- [x] Hash recorded for portable binaries.
- [x] Installation path documented.

## Environment Checklist

- [x] DNS behavior is understood.
- [x] Firewall and proxy path are understood.
- [x] Public relay use is explicitly allowed or explicitly blocked.
- [x] Private relay host and port are approved if used.
- [x] Relay credentials are not student-facing unless explicitly authorized.
- [x] Monitoring team is informed if required.
- [x] Transfer path does not leave approved scope unexpectedly.

## Private Relay Checks

If using a private relay:

```bash
ps aux | grep croc
ss -lntp | grep 9009
```

- [x] Relay process is running.
- [x] Required TCP ports are listening.
- [x] Inbound access is restricted to approved source ranges where feasible.
- [x] Relay password is stored and shared according to course policy.
- [x] Relay logs are handled according to course policy.

## Student Export Safety Checks

- [x] `01-student-quickstart.md` exports.
- [x] `00-extension-overview.md` does not export.
- [x] `02-cadre-guide.md` does not export.
- [x] `03-validation-checklist.md` does not export.
- [x] `scripts/**` does not export.
- [x] Only `assets/approved-student-assets/**` exports from the asset tree.
- [x] No real credentials, relay passwords, internal-only hostnames, public targets, or uncontrolled infrastructure references appear in the student export.

## Functional Success Criteria

- [x] Sender can send a benign file.
- [x] Receiver can receive the benign file.
- [x] Hash validation succeeds.
- [x] Folder transfer works if demonstrated.
- [x] Private relay variant works if demonstrated.
- [x] Local discovery is disabled with `--no-local` when required.
- [x] Student record includes sender, receiver, filename, hash, purpose, and cleanup state.

## Failure Conditions

Stop delivery or switch to an approved fallback if:

- [x] transfer requires unapproved public relay use;
- [x] relay behavior is not understood;
- [x] endpoint identity is uncertain;
- [x] package contents cannot be reviewed;
- [x] students attempt to transfer unapproved files;
- [x] monitoring or policy concerns are raised; or
- [x] the activity disrupts required module or assessment delivery.

## Cleanup Checks

- [x] Temporary transfer archives removed or retained only under evidence policy.
- [x] Temporary relay containers/services stopped if not required.
- [x] Relay credentials rotated if exposed during demonstration.
- [x] Code phrases removed from shared notes or screenshots.
- [x] Delivery issues recorded for review.
