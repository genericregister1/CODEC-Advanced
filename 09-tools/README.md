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

## Portable Student Obsidian Vault

The `standard` and `markdown-only` profiles additionally create a complete portable Obsidian vault and its distribution ZIP. For a vault-only build, without Pandoc, TeX, npm presentation packaging or an existing Obsidian installation, run:

```bash
python 09-tools/export_student_package.py --root . --profile obsidian-only
```

Outputs are under `dist/student-exports/<profile>/`:

- `markdown/`: the existing approved Markdown and asset export, unchanged.
- `obsidian-vault/`: student-specific navigation, the staged student content, safe `.obsidian` settings, templates, personal workspace folders and a vault manifest.
- `CODEC-Advanced-Student-Vault.zip`: the portable vault only, including hidden settings and empty workspace folders.
- `export-manifest.json`: the original export inventory plus vault information and ZIP SHA-256.

The `standard` profile also retains HTML, PDF and the existing separate student presentation build. Distribute the completed vault ZIP, not the instructor repository, its `.git` directory, or the whole `dist/` tree. Scenario releases remain separate and controlled by `export_scenario_package.py`.

The vault uses the existing export allowlist, not the cadre vault as a copy source. It creates section indexes, a student home, built-in Templates (module note, daily note, evidence report) and a personal workspace for notes, evidence and attachments. Core navigation works in Restricted mode. Sync and Publish are disabled by default; local settings and operational evidence are never copied from cadre.

Dataview 0.5.68 is the only community plugin included. Its exact binaries are from the supplied cadre repository archive and tracked in `09-tools/obsidian/vendor/dataview/`, with MIT license and a SHA-256 lock. The exporter checks those bytes before building. This deliberately does not depend on the ignored `.obsidian/plugins/dataview/` install or an Internet connection. The lock establishes reproducibility, not an independent upstream authenticity or plugin security audit. Review the upstream release (https://github.com/blacksmithgu/obsidian-dataview/releases/tag/0.5.68) before approving it for distribution. Do not copy plugin settings or other plugins from local instructor state. Dataview JavaScript and inline JavaScript queries are disabled; students must decide whether to trust and enable community plugins in Obsidian. Templater and Linter are not required for this student workflow.

In Obsidian, extract the ZIP, select **Open folder as vault**, choose `obsidian-vault`, and open its root `README.md`. The Obsidian application itself is not included. Back up or merge personal student notes before replacing a vault with a later package.

The exporter checks local note and asset links outside code examples. The existing generic export omits the 28 M01 source screenshots even though their asset index allows them for the 0.9.0 in-review baseline and requires review for 1.0.0. This patch does not expand that distribution boundary: their missing embeds become explicit notices in the vault copy only and are recorded in the vault manifest. The source notes and existing Markdown/HTML/PDF rendering are unchanged. Confirm screenshot release separately before adding them to the asset allowlist. An existing malformed external README link in EXT-010 is also noted; external URLs and heading anchors are not verified.

The `phase-1-only` profile is unchanged. Its current source catalog and course overview reference omitted M13/M14 notes, so the existing fail-closed link validation blocks that profile; resolve the profile scope separately before using it.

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
