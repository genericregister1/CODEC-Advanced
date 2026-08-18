---
id: DOC-003
title: Repository Authoring Standard
type: authoring-standard
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Repository Authoring Standard

## Ownership

- Course-wide policy and objectives: `00-course`.
- Scheduling and traceability: `01-program`.
- Instructional content: `02-modules`.
- Lab setup, reset, validation, and authoritative lab procedures: `03-labs`.
- Reusable observations and final practicals: `04-assessments`.
- Integrated scenario control: `05-scenarios`.

## Naming

- Markdown files and normal directories use lowercase kebab-case.
- Module directories use `MXX-descriptive-slug`.
- Lab directories use `LAB-XX-descriptive-slug`.
- Python and lab scripts use snake_case.
- Do not place week or course-day identifiers in module names.

## Metadata

All maintained Markdown notes use YAML frontmatter. TOML is reserved for Python tooling such as `pyproject.toml`.

Mandatory fields:

```yaml
id:
title:
type:
status:
version:
owner:
audience: []
export:
last_reviewed:
tags: []
```

Controlled values:

- `status`: `draft`, `in-review`, `validated`, `deprecated`, `archived`
- `audience`: `cadre`, `student`, `shared`, `range-reference`
- `export`: `include`, `exclude`, `generated`
- `phase`: `course-wide`, `phase-1`, `phase-1-final-practical`, `phase-2-embedded`, `phase-2`

## Linking

Use explicit vault-relative Wikilinks with readable aliases:

```markdown
[[02-modules/M04-exploitation-basics/00-module-overview|M04 — Exploitation Basics]]
```

Link to authoritative content rather than copying it. Modules normally reference complete labs rather than duplicating lab instructions.

## Versioning

- Major: objective or architecture change.
- Minor: new module, major expansion, or new scenario.
- Patch: corrections and validated technical updates.
- Quote versions in YAML, for example `version: "1.2.0"`.

## Daily Delivery Controls

Every instructional day begins with a recap of the previous day and ends with a structured wrap-up. These are controlled by instructor operations and POI blocks, not copied into every module.
