---
id: DOC-130
title: Initial Migration Plan
type: migration-plan
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
---

# Initial Migration Plan

| Existing source | Destination | Action | Review requirement |
|---|---|---|---|
| `Exploitation Basics.md` | `02-modules/M04-exploitation-basics/` | Split into overview, instructor guide, student notes, lab integration, checks, references, and presentation | Validate tool versions, public exploit source, commands, and wording |
| `labs/labs-index.md` | `03-labs/lab-index.md` and lab overview files | Replace with normalized index and stable identifiers | Verify download URLs and checksums |
| File Transfers lab guide/reference/checklist | `03-labs/LAB-01-file-transfers/` | Move, rename, add metadata, update links | Validate student/cadre boundary |
| Scanning, Enumeration & Exploitation lab set | `03-labs/LAB-02-scanning-enumeration-exploitation/` | Move, rename, add metadata, update links | Validate M03, M04, M13, M14 mapping |
| Play Ground lab set | `03-labs/LAB-03-play-ground/` | Move, rename, add metadata, update links | Validate M05–M07 mapping |
| Proving Grounds lab set | `03-labs/LAB-04-proving-grounds/` | Move, rename, add metadata, update links | Validate M08–M12 mapping |
| Shared cheatsheets | `06-resources/shared-quick-reference/common-cheatsheets/` | Rename to lowercase kebab-case, add controlled metadata, update index links | Review export suitability |
| Original prompts and clarification records | Outside active vault or migration staging | Do not treat as course authority | Retain only if project provenance is required |

## M04 Content Decisions

- Keep exploitation and authentication-testing topics in M04 as approved.
- Replace missing raw Mermaid embeds with presentation-ready text diagrams until validated diagram sources are created.
- Treat AuthLab as part of LAB-02, not a new module-local lab.
- Do not automatically preserve unvalidated public exploit URLs as authoritative instructions.

## Link Update Plan

- Replace all `labs/shared/...` links with normalized `03-labs/...` paths.
- Link modules to lab overviews and quick references.
- Keep lab guides and validation checklists cadre-only.
- Validate links before release; initial automated validator covers structure and metadata only.
