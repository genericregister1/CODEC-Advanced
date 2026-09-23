---
id: PRES-{{module-id}}-NOTES
title: {{module-id}} Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: module-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: [presentation]
module: {{module-id}}
---
# Speaker Notes Template

Use this template when creating cadre-only speaker notes for a module presentation. Replace every placeholder before committing the generated module file.

## Frontmatter Template

```yaml
---
id: PRES-<MODULE-ID>-NOTES
title: <MODULE-ID> Presentation Speaker Notes
type: presentation-notes
status: draft
version: "0.1.0"
owner: module-owner
audience: [cadre]
export: exclude
last_reviewed: null
tags: [presentation]
module: <MODULE-ID>
---
```

## Notes Body Template

```markdown
# Speaker Notes

## title

Set the operational context and authorization boundary.

## objectives

Connect objectives to the practical activity.

## context

Explain why the capability matters.

## concepts

Address likely misconceptions.

## workflow

Emphasize decision points and evidence.

## practical

Confirm lab state, stop conditions, and safety boundaries.

## summary

Ask the defined instructor-check questions and identify any remediation triggers.
```

## Authoring Rules

- Speaker notes are cadre-only and must remain excluded from student export.
- Do not include hidden scenario state unless the presentation is explicitly scenario-controlled.
- Keep notes aligned to slide identifiers in `slides.md`.
- Link to lab or module runbooks instead of duplicating long procedures.
