---
id: DOC-111
title: Reveal.js Presentation Tools
type: presentation-tools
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
tags: []
---
# Reveal.js Presentation Tools

The presentation toolchain validates and builds reveal.js-based module presentations from repository Markdown source.

## Install JavaScript Dependencies

```bash
cd 09-tools/presentations
npm install
```

The npm package supplies reveal.js and supporting dependencies required for standalone presentation builds.

## Validate Presentations

From the repository root:

```bash
python 09-tools/presentations/validate_presentations.py
```

Validation checks presentation metadata, required files, slide identifiers, and source structure.

## Build Profiles

```bash
python 09-tools/presentations/build_presentations.py --profile app-import
python 09-tools/presentations/build_presentations.py --profile standalone-student
python 09-tools/presentations/build_presentations.py --profile standalone-cadre
```

Limit a build to one module with:

```bash
python 09-tools/presentations/build_presentations.py --module M04 --profile app-import
```

## Output Locations

Generated output is written under `dist/presentations/`. App-import packages are intended for downstream presentation tooling; standalone packages are intended for direct browser use after the dependency profile is available.

## Local Preview

```bash
python -m http.server 8000 --directory ../../dist/presentations
```

External Markdown and browser security behavior are more reliable through a local web server than by opening files directly.

## Authoring Notes

- `slides.md` is the authoritative student-safe slide source.
- `speaker-notes.md` is cadre-only and excluded from student export.
- Keep module-specific styling minimal; use the shared reveal theme where possible.
- Re-run validation after changing slides, presentation metadata, shared theme assets, or build tooling.
