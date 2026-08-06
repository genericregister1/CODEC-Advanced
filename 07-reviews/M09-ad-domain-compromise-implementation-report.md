---
id: REVIEW-M09-IMPLEMENTATION
title: M09 AD Domain Compromise Implementation Report
type: implementation-report
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-06
tags: [review, implementation, active-directory, domain-compromise]
module: M09
---

# M09 AD Domain Compromise Implementation Report

## Implementation Summary

M09 was rebuilt from scaffold to `0.9.0 in-review` as an authorized LAB-03 domain-compromise module. The implemented module follows the approved sequence:

```text
Credential Material → Identity Forgery → Controlled Impact Validation → Evidence and M10 Transition
```

The module preserves sanitized placeholders, treats CO-10 persistence wording as legacy drift, and keeps M09 focused on credential-material exposure, Kerberos ticket-forgery concepts, controlled validation, evidence, and M10 handoff.

## Authoritative Files Reviewed

- Root repository governance and authoring standards.
- `00-course/` policies, objectives, glossary, evidence and reporting context.
- `01-program/` module catalog, POI, traceability matrix, sequence, and schedule variants.
- M00, M02, M03, M04, M05, M06, M07, and M08 in-review modules.
- Existing M09 scaffold.
- LAB-03 quick reference, guide, and validation checklist.
- M10, M11, and M12 scaffold boundaries.
- Validation and presentation tooling.
- Uploaded M09 sanitized notes and approved clarification decisions.

## Implementation File List

### New or replaced M09 files

- `02-modules/M09-ad-domain-compromise/00-module-overview.md`
- `02-modules/M09-ad-domain-compromise/01-instructor-guide.md`
- `02-modules/M09-ad-domain-compromise/02-student-notes.md`
- `02-modules/M09-ad-domain-compromise/03-lab-integration.md`
- `02-modules/M09-ad-domain-compromise/04-instructor-checks.md`
- `02-modules/M09-ad-domain-compromise/05-references.md`
- `02-modules/M09-ad-domain-compromise/06-presentation/README.md`
- `02-modules/M09-ad-domain-compromise/06-presentation/presentation.yaml`
- `02-modules/M09-ad-domain-compromise/06-presentation/slides.md`
- `02-modules/M09-ad-domain-compromise/06-presentation/speaker-notes.md`
- `02-modules/M09-ad-domain-compromise/assets/demonstrations/m09-evidence-table.md`
- `02-modules/M09-ad-domain-compromise/assets/demonstrations/m09-fallback-output-map.md`
- `02-modules/M09-ad-domain-compromise/assets/exercise-files/m09-diskshadow-template.md`

### Supporting repository files

- `03-labs/LAB-03-play-ground/02-quick-reference.md`
- `03-labs/LAB-03-play-ground/03-validation-checklist.md`
- `01-program/module-catalog.md`
- `01-program/course-traceability-matrix.md`
- `00-course/glossary.md`
- `07-reviews/improvement-backlog.md`
- `CHANGELOG.md`
- `07-reviews/M09-ad-domain-compromise-implementation-report.md`

## File-by-File Change Report

| File | Change |
|---|---|
| M09 overview | Replaced scaffold with full purpose, scope, exclusions, duration, objectives, mappings, lab relationship, and completion criteria. |
| M09 instructor guide | Added 180-minute delivery guide, placeholder-control rules, timing, demonstrations, expected responses, fallback, misconceptions, and readiness gates. |
| M09 student notes | Added complete student-safe notes for DCSync, `NTDS.dit`, Backup Operators, golden/silver tickets, validation, evidence, and M10 transition. |
| M09 lab integration | Defined the LAB-03 interface, `ehrmantraut` dependency, required services, evidence root, stop conditions, and minimal lab-document impact. |
| M09 instructor checks | Added concept checks, practical observation checks, remediation triggers, controlled validation criteria, and optional expansion gate. |
| M09 references | Added technical review references for Microsoft AD/Kerberos concepts, MITRE ATT&CK context, and approved tool-project references. |
| M09 presentation files | Replaced scaffold with compact 11-slide Reveal.js deck and cadre speaker notes. |
| M09 evidence table | Added student-safe evidence worksheet. |
| M09 fallback output map | Added cadre-only fallback continuity guide. |
| M09 diskshadow template | Added placeholder-governed student exercise template to reduce typo-driven failure without embedding live commands. |
| LAB-03 quick reference | Added student-safe M09 section with evidence root, handoff, placeholder-governed workflows, validation boundary, and completion checks. |
| LAB-03 validation checklist | Added cadre-only M09 preflight section. |
| Module catalog | Updated M09 to `0.9.0 in-review`. |
| Traceability matrix | Updated CO-10 row with M09 objective set and evidence standard; noted persistence wording drift. |
| Glossary | Added concise M09 terms: Backup Operators, DCSync, KRBTGT, `NTDS.dit`, Silver Ticket, Tier 0. |
| Improvement backlog | Added M09 follow-up items for CO-10 wording, LAB-03 rehearsal, M10/M11 boundary, and export review. |
| Changelog | Added M09 implementation entry. |

## Method Classification

| Method family | Classification |
|---|---|
| Domain-compromise impact model | Required core |
| Tier 0 risk model | Required core |
| DCSync concept | Required core |
| DCSync with Impacket | Required core |
| Mimikatz DCSync | Required demonstration |
| `NTDS.dit` model | Required core |
| SYSTEM/supporting artifacts | Required core |
| Backup Operators path through `ehrmantraut` | Required core |
| Other `NTDS.dit` exposure paths | Reference only |
| Domain hash exposure and takeover implications | Required core |
| Golden ticket Linux path | Required core |
| Windows ticket tooling | Reference only |
| Silver ticket | Required demonstration, optional expansion for student execution |
| Controlled Impact Validation | Required core |
| Evidence and M10 handoff | Required core |
| AD CS compromise | Excluded |
| Pivoting, Ligolo-ng, proxychains | Excluded |
| Persistence execution | Excluded from M09; moved to later boundary handling |
| Evasion, stealth, bypass, obfuscation | Excluded |
| Blue-team recovery/remediation | Excluded except short awareness notes |

## Placeholder Preservation Report

All supplied placeholders remain in their conceptual locations. Approved normalization was applied only to:

| Original | Implemented |
|---|---|
| `<PALCEHOLDER - EXAMPLE OUTPUT>` | `<PLACEHOLDER - EXAMPLE OUTPUT>` |
| `<PLACEHOLDE - EXPORT CCACHE FILE>` | `<PLACEHOLDER - EXPORT CCACHE FILE>` |
| `<PLACEHOLDER - EXAMPLE SPN:` | `<PLACEHOLDER - EXAMPLE SPN>` |
| `[!note.]` | `[!note]` |

The placeholder `<PLACEHOLDER - CODE FOR ROBOCOPY>` was preserved exactly as approved, even though it appears under the diskshadow execution heading.

No placeholder was expanded into working offensive syntax.

## Non-Sanitized Command Handling Report

The following non-sanitized operational note was preserved because it is LAB-03-specific Kerberos time-synchronization troubleshooting:

```bash
sudo ntpdate -u hermanos-dc.lospollos.local
```

Tool and option names from the notes were retained as conceptual context where appropriate. Missing operational syntax was not generated where placeholders exist.

## `[!bug]` Resolution Report

No `[!bug]` callouts were present in the uploaded M09 notes. No bug callouts were carried into final content.

## Decisions Made

- M09 treats CO-10 persistence wording as legacy drift and records it in backlog.
- `ehrmantraut` is the M08 handoff account and must be effective on `hermanos-dc` as Backup Operators and Remote Management Users.
- DCSync and backup-mediated `NTDS.dit` are required student execution.
- Mimikatz DCSync is instructor demonstration/reference only.
- Golden ticket is required core using the Linux primary path.
- Silver ticket is required demonstration and optional student expansion.
- Default validation is bounded Kerberos-authenticated SMB/CIFS validation against `hermanos-dc`.
- LAB-03 updates are minimal and do not rebuild the lab.
- Glossary updates are concise and course-scoped.

## Unresolved Placeholders

All practical M09 command and output placeholders remain intentionally unresolved pending instructor-controlled technical validation and delivery-time population.

## Validation Report

Repository validators to run from repository root:

```powershell
C:\Vaults\.venvs\CODEC-Advanced\Scripts\python.exe 09-tools\validate_vault.py --root .
```

```powershell
C:\Vaults\.venvs\CODEC-Advanced\Scripts\python.exe 09-tools\presentations\validate_presentations.py --root .
```

Implementation validation performed in the working copy with the available Python environment:

```text
validate_vault.py: PASS
validate_presentations.py: PASS
```

Validator limitations:

- Validators check structure, required module files, metadata, unique document IDs, valid status/export/audience fields, presentation manifest, slide IDs, notes mapping, and referenced presentation assets.
- Validators do not prove technical execution viability, placeholder correctness, sensitive-output safety, live LAB-03 state, or course-objective interpretation.
- Manual review remains required before delivery.

## Student-Export Impact Report

Student-export included additions:

- M09 overview.
- M09 student notes.
- M09 evidence table.
- M09 diskshadow placeholder template.
- LAB-03 quick-reference M09 section.
- M09 student-safe presentation slides.

Student-export excluded content:

- Instructor guide.
- LAB integration file.
- Instructor checks.
- References.
- Speaker notes.
- Fallback output map.
- Implementation report.
- Traceability matrix and controlled review files.

## Presentation-Build Impact Report

M09 presentation now has:

- `presentation.yaml` at `0.9.0 in-review`.
- 11 slide identifiers.
- Speaker notes mapped to all slide IDs.
- No image-asset dependencies.
- Student-safe placeholder-only deck content.

## LAB-03 Impact Report

LAB-03 changes are minimal:

- Student quick reference includes M09 evidence root, handoff, placeholder-governed workflow references, validation boundary, and completion checks.
- Cadre validation checklist includes M09 preflight checks for `ehrmantraut`, services, tooling, time sync, artifact hygiene, and fallback readiness.
- No lab architecture or build procedure was rebuilt.

## Downstream M10 Handoff Report

M09 prepares M10 with:

- DCSync result or controlled-failure interpretation.
- `NTDS.dit` exposure interpretation.
- Backup-mediated exposure evidence.
- Domain hash exposure interpretation.
- Golden-ticket result or controlled-failure evidence.
- Silver-ticket comparison.
- Controlled validation proof.
- Sensitive-output handling note.
- Explicit stop boundary.

M10 receives interpretation and evidence references, not raw secrets.

## Deferred LAB-03 Redesign Items

- Harmonize LAB-03 network wording between “Internal Network” and “Host-only Adapter.”
- Build a future populated cadre-only M09 technical rehearsal file after lab values are validated.
- Confirm whether M10 moved-persistence content requires a program/course-objective wording update.
- Validate the full Day 5 M09/M10/M11 boundary during pilot rehearsal.

## Improvement Backlog Additions

- CO-10 persistence wording drift.
- LAB-03 M09 technical rehearsal.
- M10/M11 persistence and post-exploitation boundary check.
- M09 student-export sensitive-output review.

## Recommended Git Commit Subject

```text
feat(m09): establish AD domain compromise 0.9.0 in-review
```

## Recommended Git Commit Description

```text
Develop M09 AD Domain Compromise from scaffold to 0.9.0 in-review.

Add instructor-ready and student-ready coverage for domain-compromise impact, Tier 0 risk, DCSync, NTDS.dit exposure, Backup Operators via the M08 ehrmantraut handoff, domain hash exposure, golden ticket, silver ticket comparison, controlled validation, evidence handling, and M10 transition.

Preserve sanitized placeholders, add M09 evidence and fallback assets, update the Reveal.js presentation package, add minimal LAB-03 quick-reference and validation-checklist support, update catalog and CO-10 traceability, add glossary terms, and record CO-10 persistence wording drift for follow-up.
```

## Exact Minimal PowerShell Commands

### Review status

```powershell
git status --short
```

### Inspect intended changes

```powershell
git diff -- 02-modules/M09-ad-domain-compromise
```

```powershell
git diff -- 03-labs/LAB-03-play-ground/02-quick-reference.md 03-labs/LAB-03-play-ground/03-validation-checklist.md
```

```powershell
git diff -- 00-course/glossary.md 01-program/module-catalog.md 01-program/course-traceability-matrix.md CHANGELOG.md 07-reviews/improvement-backlog.md
```

### Run validators

```powershell
C:\Vaults\.venvs\CODEC-Advanced\Scripts\python.exe 09-tools\validate_vault.py --root .
```

```powershell
C:\Vaults\.venvs\CODEC-Advanced\Scripts\python.exe 09-tools\presentations\validate_presentations.py --root .
```

### Stage explicit intended files

```powershell
git add -- 02-modules/M09-ad-domain-compromise/00-module-overview.md 02-modules/M09-ad-domain-compromise/01-instructor-guide.md 02-modules/M09-ad-domain-compromise/02-student-notes.md 02-modules/M09-ad-domain-compromise/03-lab-integration.md 02-modules/M09-ad-domain-compromise/04-instructor-checks.md 02-modules/M09-ad-domain-compromise/05-references.md
```

```powershell
git add -- 02-modules/M09-ad-domain-compromise/06-presentation/README.md 02-modules/M09-ad-domain-compromise/06-presentation/presentation.yaml 02-modules/M09-ad-domain-compromise/06-presentation/slides.md 02-modules/M09-ad-domain-compromise/06-presentation/speaker-notes.md
```

```powershell
git add -- 02-modules/M09-ad-domain-compromise/assets/demonstrations/m09-evidence-table.md 02-modules/M09-ad-domain-compromise/assets/demonstrations/m09-fallback-output-map.md 02-modules/M09-ad-domain-compromise/assets/exercise-files/m09-diskshadow-template.md
```

```powershell
git add -- 03-labs/LAB-03-play-ground/02-quick-reference.md 03-labs/LAB-03-play-ground/03-validation-checklist.md 00-course/glossary.md 01-program/module-catalog.md 01-program/course-traceability-matrix.md CHANGELOG.md 07-reviews/improvement-backlog.md 07-reviews/M09-ad-domain-compromise-implementation-report.md
```

### Verify staged changes

```powershell
git diff --cached --name-status
```

```powershell
git diff --cached --check
```

### Create commit-message file

```powershell
@'
feat(m09): establish AD domain compromise 0.9.0 in-review

Develop M09 AD Domain Compromise from scaffold to 0.9.0 in-review.

Add instructor-ready and student-ready coverage for domain-compromise impact, Tier 0 risk, DCSync, NTDS.dit exposure, Backup Operators via the M08 ehrmantraut handoff, domain hash exposure, golden ticket, silver ticket comparison, controlled validation, evidence handling, and M10 transition.

Preserve sanitized placeholders, add M09 evidence and fallback assets, update the Reveal.js presentation package, add minimal LAB-03 quick-reference and validation-checklist support, update catalog and CO-10 traceability, add glossary terms, and record CO-10 persistence wording drift for follow-up.
'@ | Set-Content -Encoding UTF8 .git\COMMIT_EDITMSG
```

### Commit safely

```powershell
git commit -F .git\COMMIT_EDITMSG
```

### Inspect commit

```powershell
git show --stat --summary HEAD
```

```powershell
git show --name-status --oneline HEAD
```

### Confirm clean tree

```powershell
git status --short
```
