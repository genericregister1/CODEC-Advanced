---
id: S01-DOC-040
title: S01 Range Contract Control
type: scenario-range-contract-control
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [S01, range-contract, validation]
scenario: S01
---

# S01 — Range Contract Control

`S01-RANGE-001` is the controlled, implementation-independent interface between the **Municipal Treason exercise definition** and the **external cyber-range deployment implementation**.

## What the contract is

A range contract states the technical capabilities, logical state, isolation properties, services, identity relationships, continuity behavior, recovery capability, and validation conditions that a cyber-range implementation must satisfy to support a specific scenario version.

It answers:

> **What must be true for this deployment to count as a compatible S01 range?**

It does not prescribe Proxmox nodes, VMIDs, bridges, storage, Terraform/Ansible objects, interface names, checkpoint commands, or infrastructure credentials unless an implementation characteristic itself becomes exercise-visible.

## Why S01 uses a range contract

Without a contract, course design and range engineering can drift while each repository still appears locally correct. The contract prevents that by making observable requirements individually identifiable and testable. A range implementation may change technology without changing S01 as long as it still satisfies the bound contract.

## Files

- `range-contract.yaml` — normative machine-readable requirement set.
- [[01-range-requirements|Human-readable Range Requirements]] — explanatory grouped requirement view.
- [[02-validation-matrix|Validation Matrix]] — required tests/evidence and delivery gate interpretation.
- [[03-accepted-implementation-alignment|Accepted Implementation Alignment]] — owner-approved implementation conventions that align the course contract with the accepted lab build without importing operator secrets.

## Lifecycle

1. S01 design establishes an exercise requirement.
2. The requirement is expressed with a stable `S01-RC-*` ID.
3. The external range implementation declares the contract ID/version it implements.
4. Range engineering maps implementation components to the requirements in its own repository.
5. Validation tests every mandatory requirement and records evidence.
6. The cohort operating POI binds scenario version, contract version, implementation release and validation record.
7. Phase 2 go/no-go confirms that the bound combination remains valid.

## Version boundary

S01 scenario, S01 range contract and range implementation are independently versioned. This S01 range contract is `0.9.0 in-review`: requirements are sufficiently concrete for range implementation, review and evidence collection. Full rehearsal evidence, artifact placement evidence, B/C parity evidence and final go/no-go sign-off remain external validation gates before scenario-level `1.0.0 validated` promotion.

## Validation principle

Validation is requirement-based. “The range is up” is not sufficient. Mandatory requirements must have a recorded PASS or an explicitly approved exception before live S01 delivery.

## 27 November 2026 implementation reconciliation

The normative `range-contract.yaml` retains all **51 original S01-RC IDs** and `0.9.0 in-review` status. IDs `LLMNR-001/002/003` explicitly document supersession rather than deletion. `01-range-requirements.md` mirrors normative statements and `02-validation-matrix.md` distinguishes scoped technical acceptance, operator waivers and unverified course delivery requirements. No validation row implies a blanket end-to-end PASS. Formal wording replacement requires course-owner approval before an accepted contract release.
