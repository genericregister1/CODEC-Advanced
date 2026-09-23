---
id: M12-LABS
title: M12 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [lab-04, final-practical, integration]
module: M12
phase: phase-1-final-practical
labs: [LAB-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---
# M12 Lab Integration

> [!danger] Instructor-only
> This file connects M12 to LAB-04 control documents. Student-facing lab information is limited to the sanitized quick reference and assessment brief.

## Laboratories Used

| Lab                                                                          | Module objectives           | Student reference                                                                     | Cadre reference                                                                                                                                     |
| ---------------------------------------------------------------------------- | --------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[03-labs/LAB-04-proving-grounds/00-lab-overview\|LAB-04 — Proving Grounds]] | M12-LO-01 through M12-LO-08 | [[03-labs/LAB-04-proving-grounds/02-quick-reference\|LAB-04 student quick reference]] | [[03-labs/LAB-04-proving-grounds/01-lab-guide\|LAB-04 lab guide]]; [[03-labs/LAB-04-proving-grounds/03-validation-checklist\|validation checklist]] |

## LAB-04 Role in M12

LAB-04 is the dedicated Phase 1 final practical environment. It is intentionally different from earlier guided labs:

- students start without credentials;
- students are not given target IP addresses;
- the path is discoverable, not briefed;
- the environment contains intended productive paths and intentional false leads/noise;
- evidence and reasoning are assessed alongside technical result; and
- reset is snapshot-driven under instructor control.

## Required State

Before launch, the range master confirms:

- `COM-DC01`, `COM-TEMP01`, and `COM-FIELD01` are restored to the approved ready snapshots;
- all Windows LAB-04 targets use the approved host-only adapter and have no Internet/default gateway;
- the bare-metal Kali source system can access the LAB-04 host-only network and its separate normal Internet path without routing LAB-04 externally;
- LAB-04 DNS, domain services, workstation trust, WinRM, shares, scheduled task, delegated group control, and final proof path match the validation checklist;
- the initial no-credential trigger and downstream path are reproducible; and
- no previous student state remains.

## Student Starting Conditions

Students receive:

- the M12 practical briefing;
- the sanitized LAB-04 quick reference;
- the Phase 1 final practical student brief;
- the minimal report template; and
- permission to use Phase 1 notes and approved public documentation.

Students do not receive:

- target IP addresses;
- account names or credentials;
- the expected path;
- the milestone matrix;
- the hint ladder;
- instructor proof expectations; or
- LAB-04 setup/validation content.

## Expected Evidence

M12 evidence should include:

| Objective area | Expected evidence |
|---|---|
| Scope and plan | Scope acknowledgement, operating plan, workspace structure |
| Discovery | Host/service inventory and selected raw outputs |
| Initial access | Evidence that supports initial foothold or authenticated access |
| Enumeration | Domain/host identity, group, privilege, service, task, share, and relationship evidence |
| Attack path | Decision narrative showing pursued and discarded paths |
| Highest proof | Minimum sufficient proof of final access level achieved |
| Impact | Concise statement explaining what the highest access level would permit in the lab context |
| Final state | Cleanup, stop-condition, reset request, or instructor-directed final-state note |

## Assessment Artifact Ownership

Reusable M12 assessment artifacts are authoritative in [[04-assessments/phase-1-final-practical/README|Phase 1 Final Practical]]. The module links to them rather than maintaining duplicate grading/reporting files.

## Reset and Troubleshooting

Reset authority remains with the range master and chief instructor. Prefer snapshot restoration over ad hoc repair when student changes affect fairness or when final state is uncertain.

Use reset when:

- the lab is not in its ready state;
- a workstation or domain service is broken;
- a student changed a persistent condition outside expected path;
- an exercise secret or proof path was accidentally disclosed to the wrong audience;
- the same target instance must be returned to a clean state for later validation; or
- student progress is blocked by infrastructure rather than skill.

## Alternative Activity

If LAB-04 is unavailable, M12 should be delayed. Do not substitute LAB-03 as the formal final practical without TCOD approval of a validated equivalent baseline.

If a short-term outage occurs during M12, instructors may use evidence-review, report drafting, attack-path diagramming, or oral reasoning checks that do not disclose the LAB-04 solution. Resume LAB-04 only after the range master confirms readiness.
