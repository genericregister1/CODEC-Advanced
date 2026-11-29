---
id: DOC-110
title: Repository Tools
type: tools-home
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [tools, validation, export]
---
# Repository Tools

Repository tools support validation, export, scaffolding, presentation packaging, and scenario student-release generation. Run them from the repository root unless a tool-specific README states otherwise.

## Instructor Linux Setup

From the repository root on Parrot, Kali or Debian, as the normal instructor account:

```bash
bash 09-tools/bootstrap_linux.sh
# Optional HTML/PDF student export dependencies:
bash 09-tools/bootstrap_linux.sh --with-pdf
```

The bootstrap creates `.venv`, installs declared Python dependencies and the locked reveal.js runtime, validates the repository, and builds M00 as an installation smoke check. Use `--no-apt` if OS packages are already installed. No cadre exporter is needed: the private full repository is the cadre package. Do not distribute the repository to students.

For the remaining Python examples, activate the local environment first:

```bash
source .venv/bin/activate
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

The `standard` profile uses Pandoc with XeLaTeX and the DejaVu Sans / DejaVu Sans Mono fonts to preserve Unicode symbols in technical text and code. Install these dependencies with `bash 09-tools/bootstrap_linux.sh --with-pdf` on Parrot/Kali/Debian before running the export. For Windows PDF generation, install Pandoc, XeLaTeX and the same fonts separately. The exporter checks required executables before deleting an existing output and prints per-document HTML/PDF progress. Distribute only a successfully completed export, including its manifest.

PDF export also requires `rsvg-convert` (Debian package `librsvg2-bin`) for SVG diagrams. The exporter copies the explicit student-note SVG allowlist from `export_config.yaml` into both Markdown and HTML output; PDF conversion resolves resources from each note's own directory. Raw LaTeX parsing is disabled so literal Windows path separators survive. `pdf_render.lua` normalizes the decorative Kali prompt separator to `@` in PDF code blocks only, leaving Markdown and HTML unchanged. Pandoc warnings fail the export rather than silently dropping resources or glyphs. Do not distribute output from a failed run.

## Presentation Tools

Presentation tooling is documented in [[presentations/README]]. Common commands:

```bash
python 09-tools/presentations/validate_presentations.py
python 09-tools/presentations/build_presentations.py --profile app-import
```

Launch one module without manually starting a server:

```bash
bash 09-tools/present.sh M04
```

The launcher defaults to cadre mode and serves only that module on loopback. `--profile standalone-student` previews the student deck; `--profile app-import` creates the ZIP for the web app. Standalone builds use the locked npm runtime installed by the bootstrap.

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
