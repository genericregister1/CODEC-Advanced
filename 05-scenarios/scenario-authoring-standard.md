---
id: DOC-063
title: Scenario Authoring Standard
type: scenario-authoring-standard
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [scenario-authoring, metadata, ids, structure]
---

# Scenario Authoring Standard

This standard extends [[../AUTHORING-STANDARD|Repository Authoring Standard]] for `05-scenarios`. Machine-readable control structures are defined under [[schemas/README|Scenario Control Schemas]].

## Directory Naming

Scenario directories use:

```text
SXX-descriptive-slug
```

`SXX` is permanent once assigned. Renaming the descriptive slug does not change the scenario ID.

## Required Package Structure

```text
SXX-descriptive-slug/
├── README.md
├── scenario.yaml
├── 00-scenario-overview.md
├── architecture/
│   └── README.md
├── student/
│   ├── README.md
│   └── release-manifest.yaml
├── cadre/
│   ├── README.md
│   ├── attack-paths/
│   │   └── README.md
│   ├── injects/
│   │   └── README.md
│   ├── supporting-elements/
│   │   └── README.md
│   └── interventions/
│       └── README.md
├── range-contract/
│   ├── README.md
│   └── range-contract.yaml
├── assessment/
│   └── README.md
└── assets/
    ├── cadre/
    └── student/
```

Additional files and subdirectories are permitted when they preserve these ownership boundaries.

## Machine-Readable Control Files

### `scenario.yaml`

Owns package identity and machine-readable control information:

- schema version;
- scenario ID/title/version/status;
- supported POI schedule profile;
- syndicate and instance model;
- namespace templating;
- shared-service and isolation defaults;
- attack-path runtime scoping;
- range-contract binding; and
- scenario student-release configuration.

It does not replace narrative scenario documents.

### `range-contract/range-contract.yaml`

Owns the normative machine-readable range requirements and their stable requirement IDs. Narrative explanation and operator guidance live in `range-contract/README.md`; implementation mapping belongs to the external cyber-range repository.

### `student/release-manifest.yaml`

Is the explicit allowlist for generated scenario student material. A student-facing Markdown file existing under `student/` is not sufficient for release. It must also be enabled by the release manifest and pass generator safety checks.

## Markdown Metadata

All maintained scenario Markdown follows the repository mandatory frontmatter fields.

Scenario-package documents additionally include:

```yaml
scenario: S01
```

Student-releasable scenario artifacts use:

```yaml
audience: [student]
export: generated
scenario: S01
```

Scenario student material must never use `export: include`; the generic course exporter intentionally ignores `05-scenarios`.

Cadre and scenario-control content uses `export: exclude`.

## Document and Object IDs

Use stable, scenario-scoped IDs.

Recommended patterns:

| Object | Pattern | Example |
|---|---|---|
| Package/control document | `SXX-DOC-NNN` | `S01-DOC-001` |
| Attack path | `SXX-AP-NNN` | `S01-AP-003` |
| Inject | `SXX-INJ-NNN` | `S01-INJ-014` |
| Release artifact | `SXX-REL-NNN` | `S01-REL-006` |
| Range contract | `SXX-RANGE-NNN` | `S01-RANGE-001` |
| Range requirement | `SXX-RC-CAT-NNN` | `S01-RC-ISOL-001` |
| Scenario objective | `SXX-OBJ-NNN` | `S01-OBJ-004` |

Do not encode course day into a stable scenario object ID unless the day is intrinsic to the object. Timing belongs in scenario control metadata.

## Canonical Design and Runtime Instances

When multiple syndicates receive parallel copies of one enterprise design, author the enterprise, identities, paths, and trigger logic once. Use variables or an instance map for necessary namespace differences.

For S01 the canonical domain pattern is:

```text
pliesovce-{syndicate}.reb
```

with concrete instances `a`, `b`, and `c`.

Do not create duplicate A/B/C attack-path or architecture documents solely to reflect the namespace suffix. Runtime progress and generated syndicate-specific release state are separate from the canonical authored design.

## Student Release Entries

Each release-manifest artifact declares:

- stable release ID;
- enabled/disabled state;
- release mode;
- scope (`all` or `syndicate`);
- source path or per-syndicate source paths;
- optional explicit asset paths;
- optional trigger/schedule/request condition description; and
- notes required by cadre.

The generator does not decide that a real-world trigger has occurred. Cadre make that decision and invoke the correct approved release action.

## Attack Paths

Attack-path documents describe scenario state and opportunities, not a rigid command sequence. Record required starting state, observable conditions, capability transitions, consequences, evidence opportunities, alternate branches, and relevant interventions.

## Injects

Prefer condition-driven triggers. Record the default scope explicitly. Syndicate scope is the default for templated environments; global scope is an exception and must be justified by scenario design.

## Range Requirements

Write requirements as observable obligations using technology-neutral language. Each requirement should state:

- what must be true;
- category;
- criticality;
- verification method; and
- any dependency or rationale needed to interpret the requirement correctly.

Do not prescribe implementation details unless the implementation characteristic itself is an exercise requirement.

## Diagrams

Keep editable source and rendered output together. Use `.drawio` + `.svg` for complex maps and Mermaid where it is sufficient. Store spoiler-bearing diagrams under cadre assets and sanitized/releasable diagrams under student assets.
