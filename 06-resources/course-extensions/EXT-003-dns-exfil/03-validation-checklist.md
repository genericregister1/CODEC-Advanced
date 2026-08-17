---
id: EXT-003-CHECKLIST
title: EXT-003 DNS Exfiltration Validation Checklist
type: course-extension-validation-checklist
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-14
tags: [course-extension, dns, dns-exfiltration, validation, cadre]
extension: EXT-003-dns-exfil
---

# EXT-003 — DNS Exfiltration Validation Checklist

## Readiness Checklist

- [ ] Extension is approved for the cohort.
- [ ] Delivery mode is selected: discussion-only, local `.test` lab, or approved cadre demonstration.
- [ ] Instructor understands the student/cadre boundary.
- [ ] No presentation package is expected.
- [ ] Placeholder schema `<PLACEHOLDER 1>` through `<PLACEHOLDER 14>` remains intact.

## Authorization and Scope Checks

- [ ] Rules of engagement explicitly cover the exercise.
- [ ] Approved DNS zone is documented.
- [ ] Approved DNS server or authoritative host is documented.
- [ ] Approved student systems are documented.
- [ ] Approved synthetic labels are documented.
- [ ] Public DNS, public registrars, public resolvers, and cloud infrastructure are excluded unless separately approved.
- [ ] Stop-work conditions are briefed.

## Environment Checklist

- [ ] Lab DNS server is reachable from student systems.
- [ ] Lab zone resolves as expected.
- [ ] Healthcheck record is available.
- [ ] Query logging is enabled.
- [ ] Log timestamps are aligned with student systems.
- [ ] Resolver path is understood.
- [ ] No unintended public DNS path is observed.
- [ ] DNS service can be restored from snapshot or configuration backup.

## Tool Availability Checks

- [ ] Linux `dig` or approved equivalent is available.
- [ ] Windows `Resolve-DnsName` or `nslookup` is available.
- [ ] Cadre can access DNS query logs.
- [ ] Student evidence workflow is ready.
- [ ] No student system requires unapproved tool installation.

## Student Export Safety Checks

- [ ] Student quickstart contains only local `.test` hands-on steps.
- [ ] Student quickstart does not include runnable tooling-assisted DNS file-transfer workflow.
- [ ] Student quickstart does not include public infrastructure build instructions as a student exercise.
- [ ] Student quickstart does not include real domains, credentials, tokens, private keys, or production values.
- [ ] Cadre guide, validation checklist, scripts, and non-approved assets are excluded from export.

## Success Criteria

- [ ] Healthcheck query succeeds.
- [ ] Synthetic-label query reaches the approved DNS server.
- [ ] Query is visible in the expected log or confirmed by cadre.
- [ ] Student evidence identifies DNS server, zone, command, timestamp, and result.
- [ ] Students can explain why DNS labels can carry data.
- [ ] Students can explain major telemetry and OPSEC constraints.
- [ ] Students can state when to stop work.

## Failure Conditions

Stop or suspend the exercise if:

- [ ] queries are leaving the approved lab range;
- [ ] students use public resolvers or public domains without approval;
- [ ] sensitive data appears in a DNS label;
- [ ] tool-assisted transfer is attempted without explicit instructor direction;
- [ ] query volume becomes excessive;
- [ ] DNS routing or logging cannot be verified; or
- [ ] a participant attempts to apply the technique outside scope.

## Cleanup Checks

- [ ] Temporary lab queries are complete.
- [ ] Student systems are returned to baseline resolver settings.
- [ ] Approved evidence is retained.
- [ ] Raw logs are archived or deleted according to course policy.
- [ ] Snapshots are restored where required.
- [ ] No public infrastructure remains active from a temporary demonstration.
- [ ] Instructor sign-off is recorded.

## Final-State Validation

```text
Extension ID: EXT-003-dns-exfil
Delivery mode:
Lab zone:
DNS server:
Student systems:
Evidence retained:
Logs retained:
Logs deleted:
Cleanup complete:
Instructor:
Date:
```
