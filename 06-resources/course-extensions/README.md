---
id: EXT-HOME
title: Course Extensions
type: course-extension-home
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-17
tags:
  - resources
  - course-extensions
  - optional-content
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Course Extensions

Course extensions are optional course-wide add-on materials. They give cadre a controlled way to introduce practical techniques when the course schedule, student readiness, lab state, and authorization posture allow it.

Extensions are not modules, labs, assessment requirements, or guaranteed delivery blocks. They are supplemental resources that may support Phase 1, Phase 2, recovery time, or post-course self-study.

> [!warning] Extension boundary
> An extension never expands course scope by itself. Cadre must confirm the active rules of engagement, approved systems, approved files, and approved transfer path before demonstrating or assigning extension activity.

## Available Extensions

| Extension                                                                                                                                                 | Purpose                                                                                                                                                |        Student export | Presentation |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------: | -----------: |
| [[06-resources/course-extensions/EXT-001-croc/00-extension-overview\|EXT-001 — croc]]                                                                     | Secure approved file, directory, and text transfer using `croc`                                                                                        |       Quickstart only |           No |
| [[06-resources/course-extensions/EXT-002-wormhole/00-extension-overview\|EXT-002 — Magic Wormhole]]                                                       | Secure approved file, directory, and text transfer using Magic Wormhole                                                                                |       Quickstart only |           No |
| [[06-resources/course-extensions/EXT-003-dns-exfil/00-extension-overview\|EXT-003 — DNS Exfiltration]]                                                    | DNS egress-channel awareness using local `.test` labs and cadre-controlled red-team context                                                            |       Quickstart only |           No |
| [[06-resources/course-extensions/EXT-004-building-custom-wordlists/00-extension-overview\|EXT-004 — Building Custom Wordlists]]                           | Target-aware custom wordlist construction, normalization, transformation, validation, evidence handling, and benign lab dataset practice.              | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-005-password-spraying/00-extension-overview\|EXT-005 — Password Spraying]]                                           | Password spraying planning, policy enumeration, user-list governance, lockout risk management, execution boundaries, and defensive considerations.     | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-006-windows-tooling/00-extension-overview\|EXT-006 — Windows Tooling Operating Model]]                               | Windows-first assessment workflow, portable tool organization, evidence handling, legacy-tool awareness, and safe operating discipline.                | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-007-inveigh/00-extension-overview\|EXT-007 — Inveigh C# / InveighZero]]                                              | Inveigh operating model, inspect mode, bounded listener behavior, protocol exposure awareness, output handling, and defensive mapping.                 | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/00-extension-overview\|EXT-008 — Local Enumeration and Share Discovery]]          | Windows local enumeration, privilege-escalation assessment support, SMB share discovery, sensitive-file exposure review, validation, and cleanup.      | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/00-extension-overview\|EXT-009 — AD Graph and PowerShell Enumeration]]                   | BloodHound CE / SharpHound collection preparation, PowerShell-assisted AD validation, evidence handling, and reporting-quality graph analysis.         | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-010-ghostpack-toolset/00-extension-overview\|EXT-010 — GhostPack Toolset]]                                           | GhostPack assessment tooling awareness, safe enumeration boundaries, evidence handling, reviewer-boundary markers, and high-impact capability control. | Standalone quickstart |           No |
| [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/00-extension-overview\|EXT-011 — Living-off-the-Land Windows Native Tooling]] | Windows-native assessment workflow using built-in commands, PowerShell, WMI/CIM, RSAT, Sysinternals, AD Explorer, and evidence discipline.             | Standalone quickstart |           No |

## Architecture

Each extension uses the same file pattern:

```text
00-extension-overview.md       Cadre-facing purpose and introduction criteria
01-student-quickstart.md       Student-facing exportable operating guide
02-cadre-guide.md              Cadre-only delivery and recovery guidance
03-validation-checklist.md     Cadre-only readiness and final-state checks
assets/README.md               Extension-specific asset rules
scripts/README.md              Extension-specific script rules
```

Student export includes only the student quickstart and any explicitly approved student assets under `assets/approved-student-assets/`. Cadre guidance, validation checklists, overview notes, scripts, and unapproved assets are excluded from student packages.

## Student Self-Study Standard

Course extensions are optional for live delivery but mandatory for student export when marked exportable. `01-student-quickstart.md` is therefore a standalone student guide, not a brief summary. It must be detailed enough for post-course self-study inside approved lab, cyber-range, or explicitly authorized environments.

Cadre-only material should not duplicate the student guide. It should add delivery control, timing decisions, safety boundaries, validation, recovery, and instructor-only implementation context.

Recommended extension metadata:

```yaml
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: []
```

For sensitive extensions, use `sensitivity: sensitive`, define the `student_execution_boundary`, and list any `cadre_controlled_components` explicitly.


## Introduction Criteria

Cadre may introduce an extension when all conditions are true:

- the activity supports an approved course objective, lab operation, evidence workflow, or student recovery need;
- the systems involved are assigned course systems or otherwise explicitly approved for the cohort;
- the files being transferred are benign, scoped, and documented;
- the transfer path is understood and authorized;
- the extension will not displace required module or assessment time; and
- students understand that optional extension content does not authorize unsupervised external use.

## Sensitive Egress Topics

Extensions that discuss egress channels, tunneling, relay paths, exfiltration concepts, or adversary-simulation infrastructure require stricter delivery control. Use lab-only values by default, preserve placeholders for sensitive executable blocks, and do not convert optional reference material into unsupervised student runbooks.

## No Presentation Requirement

Course extensions do not require Reveal.js presentation packages. Do not create presentation files for an extension unless the course owner later changes the extension standard.
