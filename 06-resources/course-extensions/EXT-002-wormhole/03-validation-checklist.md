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

- [ ] Extension purpose and optional status are understood by the delivery team.
- [ ] Use of Magic Wormhole is approved for the cohort and environment.
- [ ] Sender and receiver systems are approved.
- [ ] Transfer package contains only benign scoped files.
- [ ] Receiver identity and destination path are known.
- [ ] Transfer documentation expectations are briefed.
- [ ] Stop-work conditions are understood.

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

- [ ] Version recorded.
- [ ] Source recorded.
- [ ] Hash recorded for portable binaries.
- [ ] Version-specific advisories reviewed.

## Environment Checklist

- [ ] DNS behavior is understood.
- [ ] Firewall and proxy path are understood.
- [ ] Default public Mailbox/Transit use is explicitly allowed or explicitly blocked.
- [ ] Controlled Mailbox Server host and port are approved if used.
- [ ] Controlled Transit Relay host and port are approved if used.
- [ ] Monitoring team is informed if required.
- [ ] Transfer path does not leave approved scope unexpectedly.
- [ ] Tor options are disabled unless written approval exists.

## Controlled Mailbox Server Checks

If using a custom Mailbox Server:

```bash
nc -vz <APPROVED_MAILBOX_HOST> <APPROVED_MAILBOX_PORT>
ps aux | grep wormhole-mailbox
```

- [ ] Service is running.
- [ ] Port is reachable from approved endpoints.
- [ ] Usage database/log handling is approved.
- [ ] Hostname and port are documented.

## Controlled Transit Relay Checks

If using a custom Transit Relay:

```bash
nc -vz <APPROVED_TRANSIT_HOST> <APPROVED_TRANSIT_PORT>
ps aux | grep transitrelay
tail -f twistd.log
```

- [ ] Service is running.
- [ ] Port is reachable from approved endpoints.
- [ ] Relay logs are handled according to course policy.
- [ ] Hostname and port are documented.

## Student Export Safety Checks

- [ ] `01-student-quickstart.md` exports.
- [ ] `00-extension-overview.md` does not export.
- [ ] `02-cadre-guide.md` does not export.
- [ ] `03-validation-checklist.md` does not export.
- [ ] `scripts/**` does not export.
- [ ] Only `assets/approved-student-assets/**` exports from the asset tree.
- [ ] No real credentials, relay secrets, internal-only hostnames, usage databases, public targets, or uncontrolled infrastructure references appear in the student export.

## Functional Success Criteria

- [ ] Sender can send a benign file.
- [ ] Receiver can receive the benign file.
- [ ] Hash validation succeeds.
- [ ] Directory transfer works if demonstrated.
- [ ] Text transfer works if demonstrated.
- [ ] Controlled Mailbox Server variant works if demonstrated.
- [ ] Controlled Transit Relay variant works if demonstrated.
- [ ] `--no-listen` behavior is used when required.
- [ ] Student record includes sender, receiver, filename, hash, purpose, and cleanup state.

## Failure Conditions

Stop delivery or switch to an approved fallback if:

- [ ] transfer requires unapproved public service use;
- [ ] Mailbox Server or Transit Relay behavior is not understood;
- [ ] endpoint identity is uncertain;
- [ ] package contents cannot be reviewed;
- [ ] students attempt to transfer unapproved files;
- [ ] Tor options are used without approval;
- [ ] monitoring or policy concerns are raised; or
- [ ] the activity disrupts required module or assessment delivery.

## Cleanup Checks

- [ ] Temporary transfer archives removed or retained only under evidence policy.
- [ ] Temporary Mailbox/Transit services stopped if not required.
- [ ] Logs and usage databases handled according to policy.
- [ ] Wormhole codes removed from shared notes or screenshots.
- [ ] Delivery issues recorded for review.

## Final-State Validation

```text
EXT-002-wormhole final state: pass/fail
Validated by:
Date:
Tool version:
Mailbox model:
Transit model:
Student export inspected: yes/no
Notes:
```
