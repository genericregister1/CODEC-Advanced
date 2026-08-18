---
id: LAB-03-QUICK
title: LAB-03 Quick Reference
type: lab-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-12
tags: [active-directory, lab-03, quick-reference, student]
lab: LAB-03
modules: [M06, M07, M08, M09, M10, M11]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# LAB-03 — Student Quick Reference

> [!important] Module-led lab
> LAB-03 supports M06 through M11. Follow the module instructions for commands, workflow sequence, and evidence prompts. This lab quick reference provides scope, environment context, recurring safety checks, and troubleshooting boundaries only.

## Authorized Use

Use LAB-03 only during assigned course activity, only from the approved Kali source system, and only against the assigned LAB-03 environment.

Do not target public systems, instructor infrastructure, student systems, classroom services, or any system outside the LAB-03 boundary.

## Environment Summary

| Item | Student-facing value |
|---|---|
| Primary lab network | `10.10.10.0/24` |
| Domain | `lospollos.local` |
| NetBIOS | `LOSPOLLOS` |
| DNS | `10.10.10.10` |
| Primary use | M06–M11 Active Directory practice |
| Internet on target segment | Blocked / isolated |
| Additional systems | Module-directed only |

LAB-03 includes the infrastructure required for the M06 printer exercise and the M11 pivoting exercise. Use those components only when the relevant module directs you to do so.

## Operating Rules

- Confirm that your source interface is connected to the assigned LAB-03 network before starting.
- Use only credentials, files, and targets provided by the module or instructor.
- Save raw outputs that support observations and decisions.
- Treat module placeholders literally; do not replace them with public or uncontrolled targets.
- Keep screenshots focused on relevant lab evidence only.
- Stop when an address, hostname, credential, route, service, or result is outside the expected course scope.

## Evidence Expectations

| Evidence category | Capture |
|---|---|
| Scope and setup | Source system, interface, date/time, module, and lab context |
| Discovery and enumeration | Raw output files plus interpretation, not screenshots alone |
| Authentication or access | Minimum proof of the actual access level; no plaintext secrets in reports |
| Attack-path reasoning | Why the evidence supports, weakens, or changes the path hypothesis |
| Pivot or route validation | Only when M11 directs it; include route context and final teardown state |
| Cleanup/final state | Commands or notes showing that module cleanup and reset expectations were met |

Use [[../../06-resources/shared-quick-reference/common-cheatsheets/19-evidence-handling-reporting-and-reset|Evidence Handling, Reporting and Reset]] for reusable evidence-format guidance.

## Stop Conditions

Stop and contact cadre when:

- you see systems outside the assigned LAB-03 network;
- a target appears bridged, public, or Internet-routed;
- credentials work outside the lab context;
- a command would create persistence, destructive change, broad credential collection, or uncontrolled scanning not directed by the module;
- a machine cannot be restored to the required state; or
- you are unsure whether the activity remains inside scope.

## Course-Wide References

Common references are maintained in [[../../06-resources/shared-quick-reference/common-cheatsheets/00-common-cheatsheets-index|Common Cheat Sheets Index]]. They support approved course activity but do not replace module instructions or authorize extra activity.
