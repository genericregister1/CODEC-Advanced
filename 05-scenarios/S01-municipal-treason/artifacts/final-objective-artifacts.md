---
id: S01-DOC-207
title: Final Objective Artifact Control
type: scenario-final-objective-artifacts
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-08-21
tags:
- S01
- artifacts
- final-objective
scenario: S01
---

# Final Objective Artifact Control

This file controls the artifact and content requirements for the Day-15/16 final objective.

## Fixed final-objective concept

The final objective is a separate, non-AD environment representing a guerrilla FPV drone production facility associated with `nina.d`. It is introduced only after the Day-15 convergence gate. The three municipal AD environments remain isolated and do not route or trust into this final environment.

## Required final-objective content

| Item | Requirement | Notes |
|---|---|---|
| Supported-element request brief | Required | Issued through liaison after gate approval. |
| Location/access context | Required | Should be released late; may be exact or abstract depending on range implementation. |
| Device/service placeholder inventory | Required | IP cameras, alarm/security system, locks, sensors, and related building systems. |
| Allowed effects matrix | Required | Access to network, camera feeds, alarm/security control, and other approved support effects. |
| Prohibited actions list | Required | No scenario-specific prohibitions beyond course ROE, but destructive, out-of-scope, real-world, and unsafe actions remain prohibited. |
| Final success marker | Required | Demonstrated camera access and ability to interact with alarm/security controls in support of the supported element. |
| After-action evidence requirements | Required | Students document what effect was available, requested, approved, performed, and observed. |

## Device categories

Approved final-objective categories:

- IP cameras;
- alarm/security system;
- building security controller;
- locks/access-control elements;
- sensors;
- optional lighting/HVAC/building telemetry if implemented by range.

## Representative final-objective tasking text

> [!example] Cadre-controlled release text
> The supported element requests cyber support against a suspected FPV drone production facility. The combined team is to develop the local digital terrain, identify useful camera/security-system access, provide eyes-on-objective where possible, and coordinate any requested effects through the assigned liaison. Do not exceed the released objective boundary or conduct actions outside the approved final-objective environment.

## Success marker

Primary success is the combined team's ability to provide actionable support to the supported element, including:

- access to relevant camera feeds;
- ability to verify alarm/security-system state;
- ability to trigger or control approved security-system functions when requested;
- useful technical reporting to the supported element before closeout.

## Open implementation items

The exact final-objective facility name, device inventory, credentials, network addressing, and underlying range technology may remain external until implementation and rehearsal.

## 27 November 2026 implementation reconciliation

The accepted enterprise build did **not** verify the separate Day-15/16 combined non-AD facility. Camera IP/credentials, true drone-storage location, available effects and before/after authorized stop/recovery tests were explicitly deferred. Maintain the original camera/alarm/sensor/support requirements and CO-16 timebox as course design; do not fabricate planted final clues or open the release gate.
