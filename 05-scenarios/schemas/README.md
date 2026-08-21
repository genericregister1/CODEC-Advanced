---
id: DOC-064
title: Scenario Control Schemas
type: scenario-schema-index
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre, range-reference]
export: exclude
last_reviewed: 2026-08-21
tags: [scenarios, schemas, validation]
---

# Scenario Control Schemas

These YAML files use JSON Schema syntax and define the machine-readable structure for scenario control manifests.

- `scenario.schema.yaml` — package identity, schedule, syndicates, runtime defaults, contract binding, and student-release control.
- `range-contract.schema.yaml` — contract identity, compatibility, and normative range requirements.
- `release-manifest.schema.yaml` — explicit allowlist for generated scenario student artifacts.

The schemas are authoring contracts. `09-tools/validate_vault.py` currently enforces the high-value repository rules directly without requiring an additional JSON Schema runtime dependency. Future tooling may consume these schema files directly.
