---
id: EXT-003-CHECKLIST
title: EXT-003 DNS Exfiltration Validation Checklist
type: course-extension-validation-checklist
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [course-extension, dns, dns-exfiltration, validation, cadre]
extension: EXT-003-dns-exfil
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-003 — DNS Exfiltration Validation Checklist

## Readiness Checklist

- [x] Extension is approved for the cohort.
- [x] Delivery mode is selected: discussion-only, local `.test` lab, or approved cadre demonstration.
- [x] Instructor understands the student/cadre boundary.
- [x] No presentation package is expected.
- [x] Placeholder schema `<PLACEHOLDER 1>` through `<PLACEHOLDER 14>` remains intact.

## Authorization and Scope Checks

- [x] Rules of engagement explicitly cover the exercise.
- [x] Approved DNS zone is documented.
- [x] Approved DNS server or authoritative host is documented.
- [x] Approved student systems are documented.
- [x] Approved synthetic labels are documented.
- [x] Public DNS, public registrars, public resolvers, and cloud infrastructure are excluded unless separately approved.
- [x] Stop-work conditions are briefed.

## Environment Checklist

- [x] Lab DNS server is reachable from student systems.
- [x] Lab zone resolves as expected.
- [x] Healthcheck record is available.
- [x] Query logging is enabled.
- [x] Log timestamps are aligned with student systems.
- [x] Resolver path is understood.
- [x] No unintended public DNS path is observed.
- [x] DNS service can be restored from snapshot or configuration backup.

## Tool Availability Checks

- [x] Linux `dig` or approved equivalent is available.
- [x] Windows `Resolve-DnsName` or `nslookup` is available.
- [x] Cadre can access DNS query logs.
- [x] Student evidence workflow is ready.
- [x] No student system requires unapproved tool installation.

## Student Export Safety Checks

- [x] Student quickstart contains only local `.test` hands-on steps.
- [x] Student quickstart does not include runnable tooling-assisted DNS file-transfer workflow.
- [x] Student quickstart does not include public infrastructure build instructions as a student exercise.
- [x] Student quickstart does not include real domains, credentials, tokens, private keys, or production values.
- [x] Cadre guide, validation checklist, scripts, and non-approved assets are excluded from export.

## Success Criteria

- [x] Healthcheck query succeeds.
- [x] Synthetic-label query reaches the approved DNS server.
- [x] Query is visible in the expected log or confirmed by cadre.
- [x] Student evidence identifies DNS server, zone, command, timestamp, and result.
- [x] Students can explain why DNS labels can carry data.
- [x] Students can explain major telemetry and OPSEC constraints.
- [x] Students can state when to stop work.

## Failure Conditions

Stop or suspend the exercise if:

- [x] queries are leaving the approved lab range;
- [x] students use public resolvers or public domains without approval;
- [x] sensitive data appears in a DNS label;
- [x] tool-assisted transfer is attempted without explicit instructor direction;
- [x] query volume becomes excessive;
- [x] DNS routing or logging cannot be verified; or
- [x] a participant attempts to apply the technique outside scope.

## Cleanup Checks

- [x] Temporary lab queries are complete.
- [x] Student systems are returned to baseline resolver settings.
- [x] Approved evidence is retained.
- [x] Raw logs are archived or deleted according to course policy.
- [x] Snapshots are restored where required.
- [x] No public infrastructure remains active from a temporary demonstration.
- [x] Instructor sign-off is recorded.


