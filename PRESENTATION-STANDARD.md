---
id: DOC-004
title: Presentation Standard
type: presentation-standard
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
---

# Presentation Standard

Every module contains a reveal.js-compatible Markdown presentation package under `06-presentation`.

## Authoritative Files

- `slides.md`: student-safe authoritative slide source.
- `presentation.yaml`: sidecar metadata and reveal.js configuration.
- `speaker-notes.md`: cadre-only notes keyed to stable slide identifiers.
- `assets/`: presentation-specific files.

Do not add YAML frontmatter to `slides.md`; reveal.js uses `---` as a horizontal slide separator.

## Separators

- Horizontal slide: a line containing `---`.
- Vertical slide: a line containing `--`.
- Each slide begins with `<!-- slide-id: stable-id -->`.

## Local Delivery

On Parrot/Kali/Debian, run the one-time bootstrap from the repository root:

```bash
bash 09-tools/bootstrap_linux.sh
bash 09-tools/present.sh M04
```

The launcher builds the selected deck and serves only that directory on loopback. Cadre is the default profile; use `--profile standalone-student` for a student preview or `--profile app-import` to generate the import ZIP. Cadre speaker notes are embedded in generated HTML; never distribute a cadre deck or expose its local server to the network. See [[09-tools/presentations/README|Presentation Tools]] for full operating instructions, keyboard controls and portable standalone use.

## Generated Profiles

- `app-import`: ZIP containing manifest, student-safe Markdown, and assets.
- `standalone-student`: portable reveal.js deck without cadre notes.
- `standalone-cadre`: portable reveal.js deck with merged speaker notes.

Generated files are written to `dist/presentations` and are not authoritative.
