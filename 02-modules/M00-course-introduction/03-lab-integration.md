---
id: M00-LABS
title: M00 Lab Integration
type: lab-integration
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [m00, readiness, virtualbox, isolation, bare-metal-kali]
module: M00
labs: []
module_objectives: [M00-LO-02, M00-LO-05, M00-LO-06, M00-LO-07]
poi_activities: [P1-M00-01]
---

# M00 Lab Integration

## Integration Decision

M00 has no dedicated laboratory identifier. The workstation and lab-readiness work is an **embedded readiness practical** within `P1-M00-01` because its purpose is to confirm student and platform readiness for later laboratories rather than to teach a separate target-specific workflow.

Creating `LAB-00` would conflict with the authoritative laboratory baseline. M00 instead verifies the source system, local VirtualBox inventory, isolation model, access paths, evidence workspace, and support process used by LAB-01 through LAB-04.

## Authority Boundary

| Owner | Authority |
|---|---|
| M00 | Student operating readiness, source/interface verification, basic VM inspection, evidence workspace, and readiness observation |
| Individual lab package | Exact topology, target identity, credentials, setup, validation, snapshot, reset, and troubleshooting |
| Cohort build manifest | Approved Kali, VirtualBox, application, VM, and version baseline |
| Cohort environment brief | Classroom, Internet, internal service, lab, range, access, scope, and support details |
| Backend/range personnel | Repairs, imports, network changes, replacement workstation, and infrastructure recovery |
| Chief instructor | Go/no-go, readiness hold, remediation priority, and permitted fallback |

M00 must not copy changing target addresses, credentials, adapter names, or snapshot names from draft laboratory documents.

## Source-System Model

The assigned bare-metal Kali workstation is the normal course source system, attack host, attack machine, or attack box. No Kali VM is used during the course.

Students must be able to identify:

- the bare-metal Kali host;
- the interface used for approved Internet or classroom services;
- the interface used for an isolated local lab path;
- the route selected for an approved destination; and
- the difference between a source system, a target VM, an internal service, and the Phase 2 range.

## High-Level Environment Model

```text
Approved Internet / research services
              ▲
              │ approved workstation interface
              │
      Bare-metal Kali workstation
              │
              │ VirtualBox host-only path
              ▼
     Intentionally vulnerable lab VMs

Internal classroom services and the Phase 2 range use cohort-defined
access paths documented in the completed cohort environment brief.
```

The diagram is conceptual. The completed cohort environment brief and lab guides own actual services, addresses, credentials, and routes.

## VirtualBox Network Modes

| Mode | Basic relationship | M00 treatment |
|---|---|---|
| Host-only Adapter | Host and selected guests communicate on an isolated local segment | Expected default for intentionally vulnerable local targets; inspect, do not create or change |
| Internal Network | Guests communicate only with guests attached to the same named internal network | Explain and identify where used; do not modify |
| NAT | Guest can normally initiate outbound connectivity through the host | Explain why it is inappropriate for many vulnerable targets unless the lab explicitly requires it |
| Bridged Adapter | Guest appears on the external network through a host interface | Treat as high risk for vulnerable targets; stop and notify cadre if unexpected |

Host-only networking supports local isolation by keeping vulnerable targets away from the external classroom or Internet-facing network while still allowing the bare-metal source system to reach them through the approved host-only interface.

## Required Starting State

Before student activity, cadre must verify:

- the cohort build manifest is available;
- all student workstations use the approved bare-metal Kali baseline;
- required applications are installed;
- the expected four lab packages and exact VM names are documented;
- one designated low-risk VM is selected for the startup check;
- all local target adapters match their authoritative lab design;
- required snapshots exist;
- no target is unexpectedly bridged or attached to an unapproved NAT path;
- the approved Internet, internal-service, and lab connectivity checks are available;
- the approved evidence root and submission route are known; and
- backend/range support is reachable.

## Student Readiness Sequence

Students perform the following through the VirtualBox GUI:

1. Confirm the installed VirtualBox version against the cohort build manifest.
2. Confirm the four delivered lab packages.
3. Confirm the exact expected VM names.
4. Confirm that no unauthorized VM is running.
5. Inspect each target’s configured network mode without changing it.
6. Identify host-only, internal, NAT, or bridged adapters where present.
7. Confirm expected snapshot names without creating, deleting, or renaming snapshots.
8. Start the designated readiness VM.
9. Observe expected boot behavior without logging in unless directed.
10. Confirm the Kali route to the approved test destination.
11. Shut down or restore the VM only as directed.
12. Record the result and any infrastructure blocker.

## Student Prohibitions

Students do not:

- import or reinstall missing VMs without approval;
- create, delete, rename, or reconfigure VirtualBox networks;
- change VM adapters;
- enable bridged or NAT connectivity for a vulnerable target;
- create, delete, or rename snapshots;
- attempt to repair a missing application or target by changing the workstation baseline;
- change VPN configuration; or
- continue when the source, target, path, or VM state differs from the approved record.

## Stop Conditions

Stop the readiness activity and notify cadre when:

- a VM or lab package is missing;
- a VM name or snapshot differs materially from the manifest;
- a vulnerable target is attached to an unexpected bridged, NAT, or external interface;
- the selected route uses an unintended interface;
- a target generates unexpected Internet-bound traffic;
- the designated VM behaves differently from the approved baseline;
- an application requires unapproved installation or reconfiguration;
- course credentials or data appear in an unexpected location; or
- the student is uncertain about the next state-changing action.

Preserve the visible state before changing it unless continued operation creates immediate impact. Follow instructor direction for pause, power-off, adapter disconnection, or other recovery action.

## Expected Evidence

The readiness record should include:

- installed Kali version and cohort baseline result;
- installed VirtualBox version and cohort baseline result;
- free-storage percentage;
- required application status;
- four lab packages and exact VM inventory;
- adapter-mode inspection result;
- snapshot-awareness result;
- designated VM startup result;
- Internet, internal-service, and lab-route checks;
- Obsidian vault and evidence workspace status;
- policy acknowledgement;
- infrastructure blockers and owner; and
- final readiness decision.

Raw screenshots are not required for every item. Use screenshots only when GUI state must be preserved or a discrepancy requires escalation.

## Reset and Final State

At the end of M00:

- temporary test listeners are closed;
- temporary addresses or routes are removed only if an instructor created them for a controlled demonstration;
- any instructor-started temporary service is stopped;
- the designated VM is shut down or restored as directed;
- VirtualBox networks and snapshots remain unchanged;
- disposable Linux exercise content is removed;
- the student readiness record and evidence example are preserved; and
- unresolved infrastructure issues are assigned to backend/range personnel.

## Alternative Activity

When VirtualBox or target infrastructure is unavailable:

1. use the prepared cadre fallback showing the approved inventory, network modes, snapshots, and boot state;
2. have students identify correct and incorrect configurations from the prepared material;
3. complete the conceptual readiness checks;
4. record `Infrastructure prevented observation` for the unavailable practical item; and
5. schedule an individual recovery check when infrastructure is restored.

Prepared material supports continuity but does not permanently replace a feasible practical readiness check.

## Known Downstream Dependency

Draft lab documentation contains stale Kali-VM assumptions and must be normalized to bare-metal Kali in a separate laboratory-development workstream. M00 deliberately avoids reproducing those assumptions and records the dependency in the improvement backlog.
