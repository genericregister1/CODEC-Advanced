---
id: S01-DOC-010
title: S01 Architecture Control
type: scenario-architecture-index
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: [S01, architecture, pass-1]
scenario: S01
---

# S01 Architecture Control

This directory owns the **exercise-visible logical architecture** of Municipal Treason. It is the authoritative Pass 1 design basis from which later attack paths, injects, student disclosures, assessment mappings, and range validation are derived.

Implementation-only Proxmox, VMID, bridge/VLAN realization, IaC state, management addresses, credentials, and recovery commands remain outside CODEC Advanced unless they become exercise-visible requirements.

## Architecture documents

1. [[00-organizational-model|Organizational Model]]
2. [[01-logical-network-architecture|Logical Network Architecture]]
3. [[02-identity-and-ad-model|Identity and AD Model]]
4. [[03-services-and-applications|Services and Applications]]
5. [[04-security-and-trust-boundaries|Security and Trust Boundaries]]
6. [[05-shared-range-services|Shared Range Services]]
7. [[06-scenario-state-and-continuity|Scenario State and Continuity]]
8. [[07-pass1-authority-and-open-items|Pass 1 Authority and Open Items]]

## Cadre architecture assets

Editable diagrams.net sources and SVG renders are stored under `assets/cadre/`:

- `s01-canonical-enterprise.drawio` / `.svg`
- `s01-range-isolation-and-shared-services.drawio` / `.svg`
- `s01-web-wifi-radio-ad-boundary.drawio` / `.svg`
- `s01-ad-identity-and-delegation.drawio` / `.svg`
- `s01-day8-day10-pause-state.drawio` / `.svg`
- `s01-day15-convergence-final-objective.drawio` / `.svg`

These are **logical cadre views**, not deployment-accurate network diagrams. They intentionally omit implementation-only addresses and control-plane details that remain in the external range repository.

## Disclosure rule

Student diagrams are not derived by simply hiding labels on cadre diagrams. Student-safe views will be authored later against the controlled release model and the exact information students are entitled to know at each scenario stage.
