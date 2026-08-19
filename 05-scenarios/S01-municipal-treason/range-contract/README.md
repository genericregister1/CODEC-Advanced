---
id: S01-DOC-040
title: S01 Range Contract
type: scenario-range-contract-guide
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre, range-reference]
export: exclude
last_reviewed: 2026-08-19
tags: [S01, range-contract, validation]
scenario: S01
---

# S01 Range Contract

## Purpose

`S01-RANGE-001` is the controlled technical interface between the S01 exercise definition in CODEC Advanced and the separate cyber-range deployment repository.

The scenario package says **what exercise state and behavior must exist**. The range contract converts the parts of that design that depend on infrastructure into **testable, implementation-independent requirements**. The deployment repository decides **how to satisfy those requirements**.

## Why S01 Needs a Contract

S01 is more complex than a normal course lab. It spans one cyber range, three parallel enterprise instances, shared simulated-Internet/DNS/supporting services, independent syndicate runtime state, multiple operational days, and a mandatory state-preserving Day 9 pause. The actual implementation may evolve independently through Proxmox, VM/template, networking, storage, or automation changes.

Without a contract, the scenario and deployment repositories could drift silently. For example, both repositories could look internally correct while a deployment accidentally permits A-to-B reachability, loses Day-8 state during the Day-9 pause, or lets one syndicate mutate a shared service in a way that changes the experience of another syndicate.

The contract prevents that by giving each required behavior a stable requirement ID and validation method.

## How to Read the Contract

`range-contract.yaml` contains normative requirements. Each entry has:

- a stable requirement ID;
- category;
- mandatory/recommended criticality;
- requirement statement;
- intended verification method; and
- rationale or notes where needed.

The Markdown architecture and cadre documents explain the exercise meaning behind those requirements. The external range repository should maintain the implementation mapping and technical validation evidence.

## How Range Engineering Uses It

For each target deployment release, range engineering should:

1. identify the contract ID/version being implemented;
2. map each mandatory requirement to concrete infrastructure components in the deployment repository;
3. implement or update the range without changing the exercise meaning unless a contract change is requested;
4. validate each requirement using the stated or stronger verification method;
5. record PASS/FAIL/accepted-exception results in an external validation record; and
6. provide the implementation release/version and validation-record reference for the cohort POI.

Implementation mapping may look conceptually like:

```text
S01-RC-ISOL-001
    -> firewall/routing objects in range repository
    -> validation test XYZ
    -> PASS in validation record CR-S01-VAL-...
```

The concrete firewall objects, bridge names, VLAN IDs, VM IDs, and commands stay outside CODEC Advanced.

## How Scenario Authors Use It

When S01 design changes, scenario authors ask:

1. Does this change what the range must provide or preserve?
2. If yes, does an existing requirement still express the requirement accurately?
3. If no, update or add a contract requirement and version the contract independently.
4. Notify the range implementation workstream that the implementation/validation binding must be reviewed.

A prose-only correction to cadre guidance may change the S01 version without changing `S01-RANGE-001`. A new network relationship or required service normally changes both the S01 design and the range contract.

## How Cadre Use It Before Delivery

Before Phase 2 go/no-go, cadre do not need to inspect Proxmox or IaC details unless their role requires it. They need evidence that:

- the selected S01 version declares compatibility with the selected contract version;
- the external deployment release declares implementation of that contract version;
- mandatory contract requirements have been validated;
- any accepted exceptions are recorded and understood; and
- the cohort POI records the complete binding.

The cohort binding should include:

```text
Scenario:                    S01 <version>
Range contract:              S01-RANGE-001 <version>
Range implementation:        <external release/version>
Contract validation record:  <external validation reference>
Scenario package build:      <student package/release build reference>
```

## What Is Intentionally Not Here

Do not add:

- Proxmox node/cluster configuration;
- VM IDs or storage placement;
- infrastructure management addresses;
- internal bridge/VLAN names that are not exercise-visible;
- Terraform/Ansible implementation;
- infrastructure administrative credentials;
- hypervisor or API secrets; or
- detailed recovery commands.

If deployment detail later becomes a student/cadre-visible exercise property, represent the required property in the contract while leaving the implementation mechanism external wherever possible.

## S01 Contract Baseline at Framework Stage

The current draft contract captures only decisions already approved for S01 framework design:

- three parallel instances of one canonical enterprise design;
- namespaces `pliesovce-a.reb`, `pliesovce-b.reb`, `pliesovce-c.reb`;
- logical isolation between enterprise instances;
- shared simulated-Internet/DNS/supporting-service plane;
- no cross-syndicate side effects by default;
- independent syndicate runtime state;
- Day 9 student S01 access suspension;
- preservation of end-of-Day-8 state for Day 10;
- controlled reset/recovery capability; and
- contract-based validation before go/no-go.

Detailed network, host, identity, service, trust, initial-state, and recovery requirements will be added from the Scenario/AD and Cyber Range extracts.
