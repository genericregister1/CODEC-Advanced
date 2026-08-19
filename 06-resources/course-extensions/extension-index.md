---
id: EXT-INDEX
title: Course Extension Index
type: course-extension-index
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
  - index
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Course Extension Index

This index tracks optional course extensions. Extensions are controlled resources, not module dependencies.

| ID                                         | Extension                                                                                                                                       | Primary use                                                                                | Best fit                              | Sensitivity | Student export                  | Status    |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------- | ----------- | ------------------------------- | --------- |
| EXT-001-croc                               | [[06-resources/course-extensions/EXT-001-croc/00-extension-overview\|croc secure transfer]]                                                     | Approved file, folder, and text transfer using `croc`                                      | Phase 1, Phase 2, post-course reading | standard    | `01-student-quickstart.md` only | validated |
| EXT-002-wormhole                           | [[06-resources/course-extensions/EXT-002-wormhole/00-extension-overview\|Magic Wormhole secure transfer]]                                       | Approved file, folder, and text transfer using Magic Wormhole                              | Phase 1, Phase 2, post-course reading | standard    | `01-student-quickstart.md` only | validated |
| EXT-003-dns-exfil                          | [[06-resources/course-extensions/EXT-003-dns-exfil/00-extension-overview\|DNS Exfiltration]]                                                    | DNS egress-channel awareness using local `.test` labs and conceptual red-team architecture | Phase 2, post-course reading          | sensitive   | `01-student-quickstart.md` only | in-review |
| EXT-004-building-custom-wordlists          | [[06-resources/course-extensions/EXT-004-building-custom-wordlists/00-extension-overview\|Building Custom Wordlists]]                           | Custom wordlist construction and evidence-quality methodology                              | Phase 1, Phase 2, post-course reading | standard    | `01-student-quickstart.md` only | validated |
| EXT-005-password-spraying                  | [[06-resources/course-extensions/EXT-005-password-spraying/00-extension-overview\|Password Spraying]]                                           | Authorized password spraying preparation and lab-safe execution discipline                 | Phase 1, Phase 2, post-course reading | sensitive   | `01-student-quickstart.md` only | validated |
| EXT-006-windows-tooling                    | [[06-resources/course-extensions/EXT-006-windows-tooling/00-extension-overview\|Windows Tooling Operating Model]]                               | Windows workstation assessment operating model and tool governance                         | Phase 1, Phase 2, post-course reading | standard    | `01-student-quickstart.md` only | in-review |
| EXT-007-inveigh                            | [[06-resources/course-extensions/EXT-007-inveigh/00-extension-overview\|Inveigh C# / InveighZero]]                                              | Authorized name-resolution and authentication-surface validation with Inveigh              | Phase 2, post-course reading          | sensitive   | `01-student-quickstart.md` only | in-review |
| EXT-008-local-enum-and-share-discovery     | [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/00-extension-overview\|Local Enumeration and Share Discovery]]          | Local Windows enumeration and share exposure validation                                    | Phase 2, post-course reading          | standard    | `01-student-quickstart.md` only | in-review |
| EXT-009-ad-graph-and-powershell            | [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/00-extension-overview\|AD Graph and PowerShell Enumeration]]                   | AD relationship collection and PowerShell validation                                       | Phase 2, post-course reading          | standard    | `01-student-quickstart.md` only | in-review |
| EXT-010-ghostpack-toolset                  | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/00-extension-overview\|GhostPack Toolset]]                                           | GhostPack toolset awareness and controlled Windows assessment validation                   | Phase 2, post-course reading          | sensitive   | `01-student-quickstart.md` only | validated |
| EXT-011-living-off-the-land-windows-native | [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/00-extension-overview\|Living-off-the-Land Windows Native Tooling]] | Native Windows assessment and validation workflow                                          | Phase 1, Phase 2, post-course reading | standard    | `01-student-quickstart.md` only | in-review |

## Relationship to Core Course Content

- Extensions do not appear in the module catalog as required modules.
- Extensions do not create new lab dependencies.
- Extensions do not change assessment criteria.
- Extensions do not require presentation material.
- Extensions may be referenced from modules or labs only as optional supporting resources after course-owner review.

## Student Self-Study Boundary

Course extensions are optional for live delivery but mandatory for student export when marked exportable. Student-facing extension material must be standalone and self-study capable because students may leave the course with the material even when the extension was not delivered live.

The student quickstart is therefore not a short summary. It may contain detailed concepts, diagrams, safe workflows, evidence expectations, troubleshooting, cleanup, and red-team operating context. Cadre-only files provide delivery control, timing decisions, sensitive setup decisions, validation, recovery, and instructor-only context.

## Export Boundary

Student packages may include:

```text
06-resources/course-extensions/**/01-student-quickstart.md
06-resources/course-extensions/**/assets/approved-student-assets/**
```

Student packages must exclude:

```text
06-resources/course-extensions/**/00-extension-overview.md
06-resources/course-extensions/**/02-cadre-guide.md
06-resources/course-extensions/**/03-validation-checklist.md
06-resources/course-extensions/**/scripts/**
```


