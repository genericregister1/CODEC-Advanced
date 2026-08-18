---
id: DOC-131
title: Phase 3 Delivery Notes
type: delivery-notes
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: [scaffold, validation]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Phase 3 Delivery Notes

## Included

- Complete module-centric vault scaffold.
- Modules M00–M14 with standard files and reveal.js presentation packages.
- Fully scaffolded M04 — Exploitation Basics based on the supplied raw material.
- Normalized LAB-01–LAB-04 content, identifiers, metadata, paths, and export boundaries.
- Course, program, assessment, scenario, resource, review, template, archive, and tool structures.
- Python structure/metadata validation.
- Python student package export.
- Reveal.js app-import and standalone presentation builders.
- Initial migration matrix and link-update plan.

## Validation Results

- Vault structure and YAML metadata: pass.
- Presentation source and speaker-note mapping: pass.
- App-import package generation for M00–M14: pass.
- Markdown-only student export with cadre-link rejection: pass.
- Scaffold replication into a clean target followed by validation: pass.
- Standalone presentation builder path and note-merge logic: pass using a temporary mock runtime.

## External Runtime Validation Required

The delivery environment could not retrieve the npm package through its internal package mirror. On an instructor workstation, run:

```bash
cd 09-tools/presentations
npm install
python validate_presentations.py
python build_presentations.py --module M04 --profile standalone-cadre
python -m http.server 8000 --directory ../../dist/presentations
```

The repository pins reveal.js `6.0.1`. Commit the generated `package-lock.json` after the cadre validates the runtime on Windows and Linux.

## Content Review Required Before Release

- Approve final course objectives.
- Develop M00–M03 and M05–M14 content from their starter structures.
- Validate M04 Metasploit, Netcat, Hydra, Burp, wordlist, and public-exploit assumptions against the delivered images.
- Replace placeholder lab download URLs and checksums.
- Populate the cohort-specific POI.
- Select and develop a Phase 2 scenario.
