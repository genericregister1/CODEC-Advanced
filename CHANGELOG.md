---
id: DOC-002
title: CODEC Advanced Course Changelog
type: changelog
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [changelog, release, governance]
---
# CODEC Advanced Course Changelog

All notable changes to the controlled course repository are recorded here. Pre-release entries describe the development baseline and do not constitute production approval. Production status is controlled by [[00-course/release-information|Release Information]].

## Unreleased

### Planned

- Replace the controlled M04 operational placeholders with validated cadre content before M04 enters formal review or release-candidate use.
- Develop and validate M00–M14 module content and final module learning objectives.
- Approve and validate the M13/M14 web technical environment.
- Develop and approve M12, Phase 2 assessment, and scenario-control packages.
- Complete technical, presentation, export, and delivery validation for `1.0.0`.

### Added

- Fully developed M00 Course Introduction as an eight-hour `0.9.0` in-review benchmark with eight objective–condition–standard learning objectives.
- Added beginner-friendly M00 student notes using the approved Obsidian callout, checkpoint, example, warning, and readiness pattern.
- Added student-safe workstation-readiness and evidence-practice records, Linux practice data, and cadre-only fallback outputs and failure scenarios.
- Added original M00 Reveal.js diagrams and a reusable cohort environment brief template.
- Established M04 Exploitation Basics as the first `0.9.0` benchmark module while preserving the canonical six-file module structure and separate Reveal.js presentation package.
- Added controlled M04 asset records under `assets/demonstrations` and `assets/exercise-files` for proof-of-concept provenance, source pinning, package integrity, authentication demonstrations, expected behavior, troubleshooting, and export handling.
- Added stable, descriptive placeholders for exact exploit commands, payload selections, target and callback values, credentials, repository commits, checksums, expected outputs, and other cadre-only operational details.

### Changed

- Replaced Greenshot with the Kali/XFCE `xfce4-screenshooter` regional-capture workflow in M00 and the POI.
- Aligned evidence requirements, lightweight report, report template, and shared evidence cheatsheet to `DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>`.
- Expanded the evidence model with source/interface context, objective, observation, hypothesis, interpretation, result, limitation, corrective action, material assistance, and conditional final-state confirmation.
- Updated M00 catalog, POI milestone, and course traceability entries to the `0.9.0` implementation.
- Designated the current M04 benchmark as a placeholder-safe development baseline; exact operational content remains intentionally excluded until it is inserted, technically validated, and approved before formal review.
- Confirmed that controlled demonstration packages and exact authentication inputs remain excluded from standing student exports, while presentation-specific assets remain under `06-presentation/assets`.
- Corrected the reference POI from the earlier generated 18-day model to the approved 17-day calendar.
- Consolidated M00–M11 into Days 1–5, established Day 6 as a controlled stand-down, fixed M12 at eight hours maximum on Day 7, and placed the scenario introduction immediately after M12.
- Established Days 8–16 as the nine-day Phase 2 delivery window, with Day 9 protected for the formal M13/M14 instructional pause and the Phase 2 AAR protected at the end of Day 16.
- Reserved Day 17 for course-level AAR, evidence and account cleanup, equipment return, student feedback, and graduation.
- Updated module reference allocations and day placement, including an eight-hour M00, 45-minute M05, three-hour M07, four-and-a-half-hour M08, and controlled Day 4 spillover.
- Deferred detailed scenario cycles and flagged module-topic placement decisions to the appropriate future module and scenario workstreams.

## 0.9.0 — 2026-07-31 — Pre-release

### Added

- Complete 0.9.0 course-definition and governance baseline in `00-course`.
- Complete 0.9.0 program architecture in `01-program`.
- Fully populated 18-day relative reference POI with stable activity identifiers and cohort activation controls.
- Approved seven-, eight-, and nine-day Phase 2 schedule patterns.
- Detailed sixteen-objective traceability to modules, program activities, environments, observations, evidence, and deliverables.
- Cadre-assigned syndicate model with balanced seating and designated cadre coordinators.
- Explicit M13/M14 Phase 2 instructional-pause and scenario-resume model.
- Repository status and release-priority documentation at the root level.

### Changed

- Aligned module ownership to the stable sixteen-objective architecture:
  - M10 → CO-11;
  - M11 → CO-12;
  - M12 → CO-13 as its primary objective;
  - M13 → CO-14;
  - M14 → CO-15; and
  - Phase 2 Integrated Scenario → CO-16.
- Made M10 required, with a protected mandatory core and reducible enrichment only.
- Established the reference delivery as nine days for M00–M11, one full M12 day, and eight Phase 2 days.
- Established net module-planning durations for M00–M14.
- Normalized direct lab relationships:
  - LAB-01 → M02;
  - LAB-02 → M03 and M04;
  - LAB-03 → M06 through M11; and
  - LAB-04 → M12.
- Removed LAB-02 as an assumed environment for M13/M14 and recorded the web environment as `TBD` until approved.
- Distinguished the main-branch reference POI from the delivery-branch cohort operating POI.
- Updated root and course-home maturity and release-blocker statements to reflect directory-by-directory development.

### Fixed

- Added controlled frontmatter and documentation to the Markdown lab export manifest note.
- Converted two empty migration-staging legacy files into explicit archived placeholders with valid metadata.
- Corrected the stale common-cheatsheet Wikilink in the lab index.
- Resolved program, module, and lab metadata contradictions covered by the approved 0.9.0 program decisions.
- Updated the student-package exporter to derive the controlled course title, code, owner, and version from root repository metadata instead of hard-coded scaffold values.
- Excluded the unapproved S01 placeholder student brief from generated student packages.
- Validated the Markdown-only student export boundary and all generated reveal.js app-import presentation packages.

### Known Release Blockers

- Final module learning objectives and detailed module traceability are pending module development.
- The authoritative M13/M14 technical environment is not yet selected or validated.
- Phase 2 scenario, M12, reporting, observation, and instructor-operations packages remain incomplete or at scaffold maturity.
- Technical validation and final human inspection of release-candidate student exports remain required.
- Formal TCOD approval for `1.0.0` remains pending.

## 0.1.0 — 2026-07-29 — Initial Scaffold

### Added

- Initial module-centric repository scaffold.
- Normalized laboratory identifiers and baseline metadata.
- Reveal.js-compatible Markdown presentation workflow.
