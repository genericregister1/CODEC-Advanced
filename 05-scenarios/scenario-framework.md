---
id: DOC-061
title: Scenario Framework
type: scenario-framework
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [phase-2, scenarios, range-contracts, release-control]
---

# Scenario Framework

## Purpose

This framework defines how CODEC Advanced Phase 2 scenarios are designed, controlled, implemented on a cyber range, validated, versioned, and released to students. It supports multiple approved scenario packages without coupling the course repository to one infrastructure implementation.

## Authority Boundaries

| Authority | Repository location | Owns | Does not own |
|---|---|---|---|
| Course baseline | `00-course`, `01-program`, `04-assessments` | Course policy, objectives, protected schedule anchors, reusable assessment model | Scenario-specific technical state |
| Scenario / exercise design | `05-scenarios/SXX-*` | What the exercise is, intended technical state, attack-path opportunities, inject logic, disclosure rules, scenario-specific observations, range requirements | Proxmox/IaC implementation |
| Cyber-range implementation | Separate deployment repository | How the approved range contract is instantiated, configured, deployed, recovered, and technically operated | Educational objectives or scenario meaning |
| Cohort delivery | Active delivery branch / operating POI | Selected scenario/version, range-contract binding, implementation release, syndicates, dates, accepted adaptations, go/no-go | Permanent redesign without TCOD approval |

Once an upstream scenario or Active Directory design is accepted into an SXX package, `05-scenarios` becomes authoritative for what the exercise is supposed to be.

## Required Scenario Characteristics

An approved Phase 2 scenario must:

- support a multi-day integrated exercise and the selected POI schedule profile;
- use cadre-assigned syndicates and a validated range design;
- require students to integrate capabilities introduced during Phase 1 and M13/M14 as applicable;
- support adaptive instructor intervention and evidence-led decision-making;
- distinguish student-visible state from cadre-only state;
- define scenario-specific objectives and observation opportunities without duplicating reusable assessment criteria;
- define a range contract that can be validated independently of the deployment technology; and
- define controlled student-release material separately from the generic course student export.

## Scenario Package Layers

Each SXX package uses the following logical layers:

1. **Package control** — identity, lifecycle, schedule profile, dependencies, and machine-readable manifest.
2. **Architecture** — organizational, logical network, identity, service, trust, and security-boundary design.
3. **Student release material** — sanitized material eligible for baseline, scenario-start, scheduled, triggered, on-request, or syndicate-specific release.
4. **Cadre control** — master state, attack paths, injects, interventions, supporting elements, and delivery control.
5. **Range contract** — implementation-independent technical requirements the deployed cyber range must satisfy.
6. **Scenario-specific assessment mapping** — objectives and observation opportunities linked to the reusable Phase 2 assessment model.

The concrete file layout and ID rules are defined in [[scenario-authoring-standard|Scenario Authoring Standard]].

# Range Contract Model

## What a Range Contract Is

A **range contract** is the implementation-independent specification that defines the technical capabilities, logical state, isolation properties, services, identities, dependencies, reset/preservation behavior, access controls, and validation conditions that a cyber-range implementation must satisfy in order to support a specific scenario version.

The contract is the controlled interface between scenario authority and infrastructure authority:

```text
Scenario package
what must exist and why
        │
        ▼
Range contract
what technical state/capability must be provided
        │
        ▼
External cyber-range repository
how that requirement is implemented
```

A range contract is **not**:

- a Proxmox design document;
- a Terraform/Ansible inventory;
- a VM build guide;
- a management-network map;
- a place to store deployment credentials or secrets; or
- a substitute for scenario narrative, attack-path, inject, or student-brief content.

## Why Range Contracts Exist

Scenario design and infrastructure implementation have different lifecycles and owners. Without an explicit contract, they can silently drift while each repository remains internally consistent.

A contract provides:

- **traceability** — a cohort can record exactly which scenario, contract, and range implementation were used;
- **implementation freedom** — infrastructure may change hosting technology without rewriting the scenario when observable exercise behavior remains unchanged;
- **validation** — range readiness can be tested against stable requirement IDs rather than informal expectations;
- **change control** — maintainers can identify whether a change affects the scenario, the contract, the deployment implementation, or more than one layer;
- **reviewability** — exercise designers can review required state without handling low-level infrastructure details; and
- **security separation** — deployment secrets and management-plane detail stay outside the course repository.

## What Belongs in a Range Contract

A requirement belongs in the contract when the deployed range must provide or preserve it for the scenario to work as designed. Examples include:

- required logical enterprise instances and namespaces;
- network and security boundaries visible to or relevant to exercise behavior;
- required identities, host/service roles, trust relationships, and initial state;
- allowed and prohibited reachability between scenario components;
- shared-service behavior and cross-syndicate isolation properties;
- student ingress/access capabilities;
- state-preservation, reset, rollback, or checkpoint expectations;
- scenario-pause behavior;
- availability or dependency requirements that affect exercise continuity; and
- validation tests or evidence needed before go/no-go.

## What Stays in the Deployment Repository

Implementation-only data stays outside CODEC Advanced unless it becomes exercise-visible state. Typical examples are:

- Proxmox cluster/node names;
- VM IDs and template IDs;
- storage pools and Ceph details;
- management interfaces and management IPs;
- bridge/VLAN implementation details when students do not interact with them;
- Terraform resources and state;
- Ansible inventories/roles;
- deployment scripts;
- platform/API credentials;
- infrastructure administrative secrets; and
- internal recovery commands.

Use this decision rule:

> If changing a value changes what students or cadre understand, encounter, validate, or interact with during the exercise, it may be scenario or contract state. If changing it only changes how the required state is hosted or deployed, it is deployment state.

## Contract Requirement IDs

Every normative requirement receives a stable scenario-scoped ID, for example:

- `S01-RC-TOPO-001` — topology or instance requirement;
- `S01-RC-IDENT-001` — identity/domain requirement;
- `S01-RC-ISOL-001` — isolation requirement;
- `S01-RC-SHARED-001` — shared-service behavior;
- `S01-RC-ACCESS-001` — student/range access requirement;
- `S01-RC-STATE-001` — initial or preserved state;
- `S01-RC-RESET-001` — reset/recovery capability; and
- `S01-RC-VALID-001` — validation/readiness requirement.

Requirement IDs remain stable when wording is clarified without changing meaning. Material changes create a contract version change and, where necessary, a new requirement ID.

## Contract Lifecycle

The normal lifecycle is:

1. Scenario design establishes the exercise requirement.
2. Range requirements are derived from that design.
3. `range-contract.yaml` records the normative, machine-readable requirements.
4. The external cyber-range implementation declares which contract ID/version it implements.
5. Range engineering maps implementation components to contract requirements in its own repository.
6. Validation checks each applicable requirement and produces a validation record.
7. The active cohort POI binds the approved scenario version, contract version, range implementation release, and validation record.
8. Phase 2 go/no-go confirms that the bound combination remains valid for delivery.

A representative delivery binding is:

```text
Scenario:                    S01 v1.0.0
Range contract:              S01-RANGE-001 v1.0.0
Range implementation:        CR-S01 v2.3.1
Contract validation record:  <approved external record>
Scenario package build:      <generated build identifier>
```

The deployment validation evidence may remain in the cyber-range repository when it contains infrastructure-sensitive detail. The course repository stores the contract and the delivery reference to the approved validation record.

## Independent Version Lifecycles

Scenario, range contract, and deployment implementation are versioned independently.

Examples:

| Change | Scenario version | Contract version | Deployment version |
|---|---|---|---|
| Clarify instructor narrative only | likely | no change | no change |
| Replace Proxmox node but preserve behavior | no change | no change | change |
| Refactor Ansible implementation | no change | no change | change |
| Require a new shared service | likely | change | change |
| Add a required network relationship | likely | change | change |
| Fix deployment defect while preserving contract | no change | no change | change |

Compatibility between a scenario version and a contract version is declared in `scenario.yaml` and `range-contract.yaml`; it is not inferred from matching version numbers.

## Range-Contract Validation

Validation should be requirement-based rather than a single informal statement that the range is "up." At minimum, the external range validation record should be able to report a result such as:

```text
S01-RC-ISOL-001   PASS
S01-RC-STATE-001  PASS
S01-RC-RESET-001  PASS
```

A contract may define inspection, automated test, manual test, or exercise rehearsal as the verification method. Critical requirements must pass before the range is approved for delivery unless the chief instructor, range master, scenario control, and TCOD authority record an accepted exception through the approved delivery process.

# Schedule and Pause Model

Scenario packages bind to an approved POI schedule profile rather than inventing their own course calendar.

For S01 v1, the supported profile is the fully specified nine-day Days 8–16 Phase 2 window:

- Day 8 — scenario start and operations;
- Day 9 — M13/M14 instructional pause in LAB-05; **no student access to S01** and no scenario-trigger progression;
- Days 10–15 — resumed scenario operations from the preserved end-of-Day-8 state; and
- Day 16 — final operations, reporting, handback, and Phase 2 AAR.

The Day 9 contract requirement is **state continuity**, not a specific infrastructure method. The range may remain running, be suspended, checkpointed, or use another validated preservation mechanism as long as the Day 10 state is equivalent to the required preserved state and students cannot operate in S01 during the pause.

# Syndicates, Instances, and Shared Services

A scenario must distinguish the logical exercise design from runtime instances.

For S01, one canonical enterprise design is instantiated three times:

- Syndicate A → `pliesovce-a.reb`;
- Syndicate B → `pliesovce-b.reb`; and
- Syndicate C → `pliesovce-c.reb`.

The enterprise designs, tasks, intended attack-path opportunities, users, triggers, and configuration logic are authored once and instantiated per syndicate. Enterprise instances are logically isolated from each other.

Shared simulated-Internet, DNS, and other explicitly approved services may exist outside the three enterprise instances. Shared infrastructure does **not** imply shared mutable scenario state. Cross-syndicate side effects are prohibited by default and must be deliberately defined if a future scenario mechanic requires them.

# Attack-Path Model

Attack paths describe intended **exercise opportunities and state transitions**, not a mandatory tool-by-tool solution.

Each attack path should record, as applicable:

- starting condition;
- discoverable/observable condition;
- prerequisites;
- possible capability transition;
- expected evidence opportunity;
- scenario consequence;
- supporting-element interaction;
- alternate branch; and
- intervention/recovery considerations.

Recommended classifications are:

- `primary`;
- `alternate`;
- `conditional`;
- `supporting-element-enabled`;
- `decoy`;
- `unintended-but-acceptable`; and
- `prohibited-or-broken`.

For templated multi-syndicate scenarios such as S01, paths are authored once. Runtime progress is syndicate-scoped by default. A global or cross-syndicate effect must be explicitly declared.

# Inject and Trigger Model

Injects should normally be condition-driven rather than rigidly tied to a wall-clock time. A trigger may depend on:

- an attack-path state being reached;
- a reporting or coordination event;
- lack of material progress for a defined operational period;
- a supporting-element interaction;
- a scenario state change; or
- an explicitly scheduled narrative event.

Each inject declares scope. The default scope is the affected syndicate only. `global` or multi-syndicate scope must be explicit.

# Student Information Release

Scenario student material is never part of the generic course student export. Student-safe scenario artifacts use `export: generated` and are selected by the scenario release manifest.

Supported release modes are:

- `baseline` — approved material that may be prepared before the scenario-start event;
- `scenario-start` — material released during the detailed Day 8 scenario brief;
- `scheduled` — material released at an approved scenario phase/day/time;
- `triggered` — material released when a declared scenario condition is met;
- `on-request` — material released after an approved student request/RFI/access/effect workflow; and
- `syndicate-specific` — material released only to the named syndicate(s).

The repository generator determines whether an artifact is technically eligible for the requested bundle. **Cadre determine when and to whom the generated bundle is actually delivered.** Generation is not disclosure.

A scenario release artifact must never link to cadre-only or excluded content. The generator fails closed when release metadata, scope, or linked-content safety cannot be verified.

# Credential and Secret Classes

Scenario authors distinguish three classes:

1. **Infrastructure administrative secrets** — deployment/API/management credentials. Never stored in this repository.
2. **Scenario operational secrets** — exercise data or credentials intentionally present for discovery or scenario function. They may be represented in cadre-controlled scenario design when required, but student visibility is controlled by scenario state and release policy.
3. **Student-issued access data** — cohort-specific VPN, account, or access material. Prefer generation or delivery-state storage; do not place reusable live access secrets in the permanent S01 baseline.

# Assessment Boundary

`04-assessments/phase-2-mission` owns reusable Phase 2 observation criteria. An SXX package owns scenario-specific objectives, evidence opportunities, and mappings to those reusable criteria.

Do not copy the generic Phase 2 checklist into a scenario. Reference it and record where SXX creates a meaningful observation opportunity.

# Diagram Standards

Use editable sources wherever practical:

- Mermaid for logical flows, state transitions, timelines, and attack-path abstractions;
- diagrams.net / `.drawio` source plus SVG for complex network, identity, and range maps; and
- PNG only when compatibility requires it.

Maintain separate student and cadre renders when disclosure differs. A student diagram is not produced by merely obscuring labels on a cadre diagram; review the information boundary explicitly.
