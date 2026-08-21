---
id: DOC-060
title: Phase 2 Scenarios
type: scenario-home
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [phase-2, scenarios, range-contracts]
---

# Phase 2 Scenarios

`05-scenarios` is the authoritative home for **what an approved Phase 2 exercise is supposed to be**. It owns scenario design, exercise logic, student/cadre disclosure boundaries, range requirements, scenario-specific observations, and controlled student-release definitions.

It does **not** own cyber-range deployment engineering. Proxmox configuration, infrastructure-as-code, VM/template engineering, management-plane details, deployment credentials, and environment-specific automation remain in the separate cyber-range implementation repository.

The controlled interface between those authorities is the **range contract**.

## Start Here

- [[scenario-framework|Scenario Framework]] — ownership, range-contract model, runtime behavior, release controls, and lifecycle.
- [[scenario-authoring-standard|Scenario Authoring Standard]] — required package structure, IDs, metadata, and authoring rules.
- [[scenario-catalog|Scenario Catalog]] — approved and developing scenario packages.
- [[schemas/README|Scenario Control Schemas]] — machine-readable manifest contracts.

## Authority Model

```text
Course / exercise authority                    Deployment authority
05-scenarios                                   external cyber-range repository
      │                                                    │
      │ defines scenario + requirements                    │ implements
      └──────────────► range contract ◄────────────────────┘
                               │
                               ▼
                    validation / delivery binding
```

Once external design information is reviewed and incorporated into an SXX package, that package becomes authoritative for the educational and exercise definition. External design workspaces may remain useful upstream sources, but they are not consulted as delivery authority.

## Scenario Package Rule

Each scenario is a self-contained `SXX-descriptive-slug` package. Detailed structure is defined in [[scenario-authoring-standard|Scenario Authoring Standard]]. Scenario student material is excluded from the generic student export and is generated separately through the controlled scenario-release workflow.

## S01 Baseline Decisions

The first-run scenario, S01, is being designed against the fully specified **nine-day Days 8–16 reference Phase 2 window**:

- scenario operations occur on Day 8 and Days 10–16;
- Day 9 is a mandatory M13/M14 instructional pause using LAB-05;
- student access to the S01 range is suspended for Day 9;
- the end-of-Day-8 scenario state is preserved and becomes the Day-10 starting state;
- three syndicates operate against three parallel instances of one canonical enterprise design;
- the instances use `pliesovce-a.reb`, `pliesovce-b.reb`, and `pliesovce-c.reb`;
- enterprise instances are logically isolated from each other;
- selected simulated-Internet, DNS, and supporting services are shared range services; and
- shared infrastructure must not create cross-syndicate side effects unless S01 deliberately defines such behavior as a scenario mechanic.

See [[05-scenarios/S01-municipal-treason/README|S01 package control]] for the integrated Pass 1 Municipal Treason design basis and current maturity state.


## Current Review State

S01 — Municipal Treason is the first authored scenario package and is promoted to `0.9.0 in-review` for manual review. The package contains the scenario architecture, range contract, cadre control layer, student release model, artifact controls, assessment mappings, review checklists, and validation gate tracking needed for review. Validation evidence and range implementation records remain external until the scenario is promoted beyond in-review.
