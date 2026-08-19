---
id: DOC-110
title: Repository Tools
type: tools-home
status: draft
version: "0.2.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [tools, validation, export]
---
# Repository Tools

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux: source .venv/bin/activate
pip install -e .
```

## Commands

```bash
python 09-tools/validate_vault.py
python 09-tools/export_student_package.py --profile standard
python 09-tools/scaffold_course.py --target ../new-course-vault
```

Presentation tools are documented in [[presentations/README]].

## Phase 2 Scenario Student Releases

Scenario material is deliberately excluded from the generic student export. Build a separate release bundle only after scenario-control has selected the scenario, syndicate, and approved release action.

Examples after S01 student artifacts are populated and enabled:

```bash
python 09-tools/export_scenario_package.py --scenario S01 --syndicate A --mode scenario-start
python 09-tools/export_scenario_package.py --scenario S01 --syndicate B --artifact S01-REL-006
```

The scenario generator is fail-closed:

- only an enabled entry in `student/release-manifest.yaml` is eligible;
- source Markdown must be student/shared, `export: generated`, and match the selected scenario;
- syndicate scope is enforced;
- links to cadre/excluded or non-bundled generated scenario notes fail the build; and
- the output manifest records that generation establishes **eligibility only**. Cadre remain responsible for actual disclosure timing and recipient.

Configuration is in `09-tools/scenario_export_config.yaml`. Generated output defaults to `dist/scenario-exports`.
