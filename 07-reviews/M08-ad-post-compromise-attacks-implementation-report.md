---
id: REVIEW-M08-IMPLEMENTATION
title: M08 AD Post-Compromise Attacks Implementation Report
type: development-report
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-05
tags: [review, implementation, active-directory, m08]
module: M08
---

# M08 AD Post-Compromise Attacks Implementation Report

## Implementation Summary

M08 was redeveloped from scaffold `0.1.0` to complete `0.9.0` in-review content. The implementation follows the approved instructional order from the provided M08 notes: pass attacks, Windows credential storage and process context, dumping/cracking hashes, pass-attack mitigations, Kerberoasting, token impersonation, LNK file attacks, GPP `cPassword` awareness, Mimikatz, and post-compromise strategy.

The module remains placeholder-preserved. Sanitized placeholders were not expanded into complete offensive syntax. Obvious spelling errors inside placeholders were corrected per owner clarification.

## Authoritative Files Reviewed

- `AUTHORING-STANDARD.md`
- `PRESENTATION-STANDARD.md`
- `00-course/course-policies.md`
- `00-course/course-objectives.md`
- `00-course/glossary.md`
- `01-program/program-of-instruction.md`
- `01-program/module-catalog.md`
- `01-program/module-sequence.md`
- `01-program/course-traceability-matrix.md`
- `03-labs/LAB-03-play-ground/00-lab-overview.md`
- `03-labs/LAB-03-play-ground/01-lab-guide.md`
- `03-labs/LAB-03-play-ground/02-quick-reference.md`
- `03-labs/LAB-03-play-ground/03-validation-checklist.md`
- `04-assessments/evidence-requirements.md`
- `02-modules/M00-course-introduction/`
- `02-modules/M02-file-transfers/`
- `02-modules/M03-scanning-and-enumeration/`
- `02-modules/M04-exploitation-basics/`
- `02-modules/M05-active-directory-overview/`
- `02-modules/M06-ad-initial-attack-vectors/`
- `02-modules/M07-ad-post-compromise-enumeration/`
- downstream scaffolds M09 through M12 for boundary review

## Implementation File List

- `02-modules/M08-ad-post-compromise-attacks/00-module-overview.md`
- `02-modules/M08-ad-post-compromise-attacks/01-instructor-guide.md`
- `02-modules/M08-ad-post-compromise-attacks/02-student-notes.md`
- `02-modules/M08-ad-post-compromise-attacks/03-lab-integration.md`
- `02-modules/M08-ad-post-compromise-attacks/04-instructor-checks.md`
- `02-modules/M08-ad-post-compromise-attacks/05-references.md`
- `02-modules/M08-ad-post-compromise-attacks/assets/demonstrations/m08-evidence-table.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/README.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/presentation.yaml`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/slides.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/speaker-notes.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/assets/diagrams/m08-boundary-model.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/assets/diagrams/password-hash-token-decision-model.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/assets/diagrams/sam-lsa-lsass-model.md`
- `02-modules/M08-ad-post-compromise-attacks/06-presentation/assets/diagrams/kerberoasting-flow.md`
- `03-labs/LAB-03-play-ground/02-quick-reference.md`
- `01-program/module-catalog.md`
- `01-program/course-traceability-matrix.md`
- `07-reviews/improvement-backlog.md`
- `07-reviews/M08-ad-post-compromise-attacks-implementation-report.md`
- `CHANGELOG.md`

## File-by-File Change Report

| File | Change |
|---|---|
| `00-module-overview.md` | Replaced scaffold with full M08 purpose, scope, exclusions, duration, objectives, mapping, prerequisites, handoff, and completion criteria. |
| `01-instructor-guide.md` | Added complete delivery guide with timing, demonstrations, placeholder workflows, expected observations, reset, troubleshooting, and M09 handoff. |
| `02-student-notes.md` | Added complete student-facing notes with decision model, callouts, placeholders, evidence worksheet, misconceptions, and self-checks. |
| `03-lab-integration.md` | Defined LAB-03 interface, environmental prerequisites, evidence paths, fallback material, reset, and known lab-documentation gaps. |
| `04-instructor-checks.md` | Added knowledge checks, practical observation checklist, method classification, remediation guidance, and M09 readiness gate. |
| `05-references.md` | Added repository and external technical references plus version-sensitive implementation notes. |
| `m08-evidence-table.md` | Added reusable evidence worksheet and M09 handoff note template. |
| Presentation files | Built compact Reveal.js package with 12 slides and mapped speaker notes. |
| Presentation diagram assets | Added Markdown/Mermaid diagram assets for boundary, credential decisioning, SAM/LSA/LSASS, and Kerberoasting. |
| `LAB-03 Quick Reference` | Added M08 student-safe quick-reference section and renumbered following sections. |
| `module-catalog.md` | Updated M08 status/version to `in-review` / `0.9.0`. |
| `course-traceability-matrix.md` | Updated CO-09 row with M08 objective set and evidence/deliverable mapping. |
| `improvement-backlog.md` | Added M08 technical rehearsal, LAB-03 alignment, and first-delivery validation items. |
| `CHANGELOG.md` | Added unreleased M08 implementation summary. |

## Final Method Classification

| Classification | Method families |
|---|---|
| Required core | M06/M07 handoff, M08 boundary, pass-the-password, pass-the-hash, Impacket/NXC use, Windows credential storage/process context, hash dumping/cracking, Kerberoasting, token impersonation, LNK file attack, Mimikatz controlled workflow, strategy/evidence/M09 handoff |
| Required demonstration | NXC database awareness, SAM/LSA/LSASS output-category demonstration, fallback artifacts, NXC Slinky if schedule permits, token setup, Mimikatz placeholder-output interpretation |
| Optional expansion | Additional NXC/Impacket comparison, NXC Slinky demonstration, extra mitigation discussion |
| Reference only | GPP `cPassword`, over-pass-the-hash, pass-the-ticket, silver/golden ticket, DCSync, NTDS.dit handling, enterprise hardening depth |
| Excluded | Public targets, unrestricted lateral movement, persistence, broad domain compromise, Mimikatz operator depth, bypass, evasion, stealth, obfuscation, AV/EDR bypass |

## Placeholder Preservation Report

All supplied placeholders were preserved conceptually and remain placeholders in the implemented content. The following approved typo corrections were applied:

- `IMACKET` → `IMPACKET`
- `HEISEBERG` → `HEISENBERG`
- `USERNAM` → `USERNAME`
- `idealy` → `ideally`
- `ehrmentraut` → `ehrmantraut`
- `TRANFER` → `TRANSFER`
- malformed LNK transfer placeholder normalized to `<PLACEHOLDER - TO TRANSFER LNK TO DESIGNATED LOCATION>`

No placeholder was expanded into working offensive syntax.

## Non-Sanitized Command Handling Report

The supportive `echo '<NT HASH PART>' > ntlm.txt` command was retained because it prepares a local scratch file and uses placeholder material. Student quick-reference syntax uses placeholders for targets, credentials, and hashes. The exact proof password for `ehrmantraut` is mentioned only as instructor-controlled context; student-facing content uses `<PASSWORD>`. The proof group is Backup Operators, not Domain Admins.

## `[!bug]` Resolution Report

No `[!bug]` callouts were present in the supplied M08 notes. Therefore, no bug callouts were copied into final content.

## Decisions Implemented

- Evidence root standardized as `~/labs/play-ground/m08/`.
- M08 can minimally update LAB-03 quick reference.
- GPP `cPassword` remains reference only.
- Token impersonation, LNK, Mimikatz, pass attacks, hash dumping/cracking, and Kerberoasting are required student-follow content after instructor demonstration.
- No bypass/evasion/obfuscation content is included.
- M09 owns domain-compromise depth.
- The `ehrmantraut` proof action is a Backup Operators membership handoff state for M09, not a Domain Admin membership proof.

## Unresolved Placeholders

All operationally sensitive practical commands remain intentionally unresolved placeholders. These are expected instructor-populated or instructor-controlled interfaces and should be validated in the dedicated technical rehearsal before pilot delivery.

## Validation Report

Validation commands run against the working repository:

```bash
python 09-tools/validate_vault.py --root .
python 09-tools/presentations/validate_presentations.py --root .
```

Observed results:

```text
Validated root: /mnt/data/m08work/CODEC Advanced
Markdown files checked: 317
Unique document IDs: 281
PASS: structure and metadata validation completed
PASS: presentation validation completed
```

Additional manual checks confirmed that no `[!bug]` callouts remain in M08 output and that sanitized placeholders remain placeholder-governed. The spelling check flags `HEISENBERG` when searching for the original `HEISEBERG` typo because the corrected hostname contains the same substring; the final placeholder text uses `HEISENBERG`.

Validator limitations: the current validators check structure, metadata, module files, duplicate IDs, presentation manifest, slide identifiers, note mapping, and referenced assets. They do not validate instructional accuracy, safe placeholder semantics, offensive-command expansion, technical lab behavior, or student/cadre leakage beyond simple metadata controls.

## Student Export Impact

M08 overview, student notes, evidence worksheet, presentation slides, diagram assets, and LAB-03 quick-reference updates are student-exportable. Instructor guide, lab integration, instructor checks, references, speaker notes, implementation report, and program/review controls remain excluded from student export by metadata.

## Presentation Build Impact

The M08 Reveal.js source package now contains complete `slides.md`, `presentation.yaml`, and `speaker-notes.md` with stable slide identifiers. Diagram assets are Markdown/Mermaid references for instructors and future presentation enrichment; the active slide deck does not embed missing binary assets.

## LAB-03 Impact Report

The only LAB-03 file modified is the student quick reference. The update adds an M08 quick-reference section with evidence folders and student-safe placeholder syntax. LAB-03 architecture, credentials, VM build steps, and validation checklist were not modified.

## Downstream M09 Handoff Report

M08 now ends with a structured M09 handoff note covering current credential/material context, validated technique outcomes, the `ehrmantraut` Backup Operators proof-account state, highest observed privilege/impact, evidence paths, mitigation observations, sensitive-output handling, unresolved uncertainty, recommended M09 question, and cleanup/reset status.

## Deferred LAB-03 Redesign Items

- Resolve Host-only Adapter versus Internal Network wording.
- Document M08 token-session setup and reset.
- Document `ehrmantraut` Backup Operators proof-user handoff, cleanup, or snapshot restoration.
- Document LNK share placement and cleanup path.
- Document intentionally weakened Mimikatz baseline and no-bypass fallback output.
- Document M08 fallback hash/Kerberoast/token/LNK/Mimikatz artifacts.

## Improvement Backlog Additions

- `IMP-015` — M08 technical rehearsal.
- `IMP-016` — M08/LAB-03 alignment.
- `IMP-017` — M08 first-delivery validation.

## Recommended Git Commit Subject

```text
feat(m08): establish ad post-compromise attacks 0.9.0 in-review
```

## Recommended Git Commit Description

```text
Redevelop M08 AD Post-Compromise Attacks from scaffold to 0.9.0 in-review.

Add complete module overview, instructor guide, student notes, lab integration,
instructor checks, references, evidence worksheet, and Reveal.js presentation package.
Preserve sanitized placeholders while covering pass attacks, Windows credential
storage context, hash dumping and cracking, Kerberoasting, token impersonation,
LNK attacks, GPP cPassword awareness, controlled Mimikatz use, evidence handling,
Backup Operators proof handoff, reset, and M09 handoff.

Update the LAB-03 quick reference with student-safe M08 patterns, refresh module
catalog and CO-09 traceability, add M08 backlog items, and record the changelog.
```

## Minimal PowerShell Review and Commit Commands

Review status:

```powershell
git status --short
```

Inspect intended changed paths:

```powershell
git diff --name-only
```

Run validators:

```powershell
C:\Vaults\.venvs\CODEC-Advanced\Scripts\python.exe 09-toolsalidate_vault.py --root .
C:\Vaults\.venvs\CODEC-Advanced\Scripts\python.exe 09-tools\presentationsalidate_presentations.py --root .
```

Inspect the diff:

```powershell
git diff -- 02-modules/M08-ad-post-compromise-attacks 03-labs/LAB-03-play-ground/02-quick-reference.md 01-program/module-catalog.md 01-program/course-traceability-matrix.md 07-reviews/improvement-backlog.md 07-reviews/M08-ad-post-compromise-attacks-implementation-report.md CHANGELOG.md
```

Stage explicit intended files:

```powershell
git add -- 02-modules/M08-ad-post-compromise-attacks 03-labs/LAB-03-play-ground/02-quick-reference.md 01-program/module-catalog.md 01-program/course-traceability-matrix.md 07-reviews/improvement-backlog.md 07-reviews/M08-ad-post-compromise-attacks-implementation-report.md CHANGELOG.md
```

Verify staged files:

```powershell
git diff --cached --name-only
```

Create a commit-message file:

```powershell
@'
feat(m08): establish ad post-compromise attacks 0.9.0 in-review

Redevelop M08 AD Post-Compromise Attacks from scaffold to 0.9.0 in-review.

Add complete module overview, instructor guide, student notes, lab integration,
instructor checks, references, evidence worksheet, and Reveal.js presentation package.
Preserve sanitized placeholders while covering pass attacks, Windows credential
storage context, hash dumping and cracking, Kerberoasting, token impersonation,
LNK attacks, GPP cPassword awareness, controlled Mimikatz use, evidence handling,
Backup Operators proof handoff, reset, and M09 handoff.

Update the LAB-03 quick reference with student-safe M08 patterns, refresh module
catalog and CO-09 traceability, add M08 backlog items, and record the changelog.
'@ | Set-Content -Encoding UTF8 .git\COMMIT_EDITMSG
```

Commit:

```powershell
git commit -F .git\COMMIT_EDITMSG
```

Inspect commit:

```powershell
git show --stat --summary HEAD
```

Confirm clean tree:

```powershell
git status --short
```
