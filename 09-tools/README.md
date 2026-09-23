---
id: DOC-110
title: Repository Tools
type: tools-home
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
tags: [tools, validation, export]
---
# Repository Tools

Repository tools support validation, export, scaffolding, presentation packaging, and scenario student-release generation. Run them from the repository root unless a tool-specific README states otherwise.

## Python Setup

```bash
python -m venv .venv
# Windows: .venv\Scriptsctivate
# Linux/macOS: source .venv/bin/activate
pip install -e .
```

## Core Validation

```bash
python 09-tools/validate_vault.py --root .
```

This validates required top-level structure, module/scenario files, frontmatter fields, controlled vocabulary values, duplicate IDs, and export-safety rules enforced by the repository validator.

## Student Export

```bash
python 09-tools/export_student_package.py --root . --profile markdown-only
python 09-tools/export_student_package.py --root . --profile standard
```

The generic student export excludes scenario-control material and cadre-only content. Scenario releases are built separately.

## Presentation Tools

Presentation tooling is documented in [[presentations/README]]. Common commands:

```bash
python 09-tools/presentations/validate_presentations.py
python 09-tools/presentations/build_presentations.py --profile app-import
```

Standalone presentation builds require npm dependencies in `09-tools/presentations`.

## Scenario Student Releases

Scenario material is deliberately excluded from the generic student export. Build a separate release bundle only after scenario-control has selected the scenario, syndicate, and approved release action.

```bash
python 09-tools/export_scenario_package.py --scenario S01 --syndicate A --mode scenario-start
python 09-tools/export_scenario_package.py --scenario S01 --syndicate B --artifact S01-REL-006
```

The scenario generator is fail-closed:

- only enabled entries in `student/release-manifest.yaml` are eligible;
- source Markdown must be student/shared, `export: generated`, and match the selected scenario;
- syndicate scope is enforced;
- links to cadre/excluded or non-bundled generated scenario notes fail the build; and
- the output manifest records that generation establishes eligibility only.

Configuration is in `09-tools/scenario_export_config.yaml`. Generated output defaults to `dist/scenario-exports`.

## Scaffolding

```bash
python 09-tools/scaffold_course.py --target ../new-course-vault
```

Use scaffolding only as a starting point. Generated content still requires normal authoring and validation.
