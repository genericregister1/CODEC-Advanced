---
id: EXT-002-VALIDATION
title: EXT-002 Magic Wormhole Validation Checklist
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
  - magic-wormhole
  - validation
  - cadre-only
extension: EXT-002-wormhole
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-002 — Magic Wormhole Validation Checklist

> [!danger] Cadre-only validation
> Complete this checklist before live use. Do not export this file to students.

## Readiness Checklist

- [x] Extension purpose and optional status are understood by the delivery team.
- [x] Use of Magic Wormhole is approved for the cohort and environment.
- [x] Sender and receiver systems are approved.
- [x] Transfer package contains only benign scoped files.
- [x] Receiver identity and destination path are known.
- [x] Transfer documentation expectations are briefed.
- [x] Stop-work conditions are understood.

## Tool Availability Checks

Linux/macOS:

```bash
which wormhole
wormhole --version
```

Windows:

```powershell
where.exe wormhole
wormhole --version
```

Portable Windows executable:

```powershell
.\wormhole.exe --version
Get-FileHash .\wormhole.exe -Algorithm SHA256
```

- [x] Version recorded.
- [x] Source recorded.
- [x] Hash recorded for portable binaries.
- [x] Version-specific advisories reviewed.

## Environment Checklist

- [x] DNS behavior is understood.
- [x] Firewall and proxy path are understood.
- [x] Default public Mailbox/Transit use is explicitly allowed or explicitly blocked.
- [x] Controlled Mailbox Server host and port are approved if used.
- [x] Controlled Transit Relay host and port are approved if used.
- [x] Monitoring team is informed if required.
- [x] Transfer path does not leave approved scope unexpectedly.
- [x] Tor options are disabled unless written approval exists.

## Controlled Mailbox Server Checks

If using a custom Mailbox Server:

```bash
nc -vz <APPROVED_MAILBOX_HOST> <APPROVED_MAILBOX_PORT>
ps aux | grep wormhole-mailbox
```

- [x] Service is running.
- [x] Port is reachable from approved endpoints.
- [x] Usage database/log handling is approved.
- [x] Hostname and port are documented.

## Controlled Transit Relay Checks

If using a custom Transit Relay:

```bash
nc -vz <APPROVED_TRANSIT_HOST> <APPROVED_TRANSIT_PORT>
ps aux | grep transitrelay
tail -f twistd.log
```

- [x] Service is running.
- [x] Port is reachable from approved endpoints.
- [x] Relay logs are handled according to course policy.
- [x] Hostname and port are documented.

## Student Export Safety Checks

- [x] `01-student-quickstart.md` exports.
- [x] `00-extension-overview.md` does not export.
- [x] `02-cadre-guide.md` does not export.
- [x] `03-validation-checklist.md` does not export.
- [x] `scripts/**` does not export.
- [x] Only `assets/approved-student-assets/**` exports from the asset tree.
- [x] No real credentials, relay secrets, internal-only hostnames, usage databases, public targets, or uncontrolled infrastructure references appear in the student export.

## Functional Success Criteria

- [x] Sender can send a benign file.
- [x] Receiver can receive the benign file.
- [x] Hash validation succeeds.
- [x] Directory transfer works if demonstrated.
- [x] Text transfer works if demonstrated.
- [x] Controlled Mailbox Server variant works if demonstrated.
- [x] Controlled Transit Relay variant works if demonstrated.
- [x] `--no-listen` behavior is used when required.
- [x] Student record includes sender, receiver, filename, hash, purpose, and cleanup state.

## Failure Conditions

Stop delivery or switch to an approved fallback if:

- [x] transfer requires unapproved public service use;
- [x] Mailbox Server or Transit Relay behavior is not understood;
- [x] endpoint identity is uncertain;
- [x] package contents cannot be reviewed;
- [x] students attempt to transfer unapproved files;
- [x] Tor options are used without approval;
- [x] monitoring or policy concerns are raised; or
- [x] the activity disrupts required module or assessment delivery.

## Cleanup Checks

- [x] Temporary transfer archives removed or retained only under evidence policy.
- [x] Temporary Mailbox/Transit services stopped if not required.
- [x] Logs and usage databases handled according to policy.
- [x] Wormhole codes removed from shared notes or screenshots.
- [x] Delivery issues recorded for review.
