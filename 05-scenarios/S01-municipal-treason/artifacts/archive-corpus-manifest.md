---
id: S01-DOC-205
title: S01 Archive Corpus Manifest
type: scenario-artifact-corpus
status: in-review
version: "1.0.1"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-11-29
tags:
- S01
- artifacts
- archive
- corpus
scenario: S01
---

# S01 Archive Corpus Manifest

The archive corpus is the large in-world document set that creates municipal realism and hides evidence among normal business records.

## External corpus summary

The full generated package is external/generated content and may remain outside the CODEC repository. Historical generator/source characteristics below (not a live deployed-file count):

| Category | Value |
|---|---|
| Coverage period | 2023-2025 |
| Logical documents | 1,634 PDFs |
| Full archive files | 1,950 files |
| Editable templates | 16 DOCX templates |
| CSV attachments | 144 |
| CSV tables | 66 |
| JSONL tables | 66 |
| XLSX workbooks | 6 |
| Population data | 2,200 residents, 850 households, 850 properties |
| Financial/tax data | 5,850 tax assessments and 5,850 payments |
| Municipal governance | 24 council meetings, 163 resolutions, 42 committee meetings |
| Staff/community data | 18 employees, 60 cultural events, 60 rentals, 45 social assistance cases |

## Document distribution

| Document type | Count |
|---|---:|
| Incoming invoices | 360 |
| Purchase orders | 180 |
| Payment confirmations | 180 |
| Incoming correspondence | 100 |
| Outgoing correspondence | 100 |
| Tax decisions | 90 |
| Municipal public address announcements | 90 |
| Maintenance records | 72 |
| Issued invoices | 72 |
| Contracts | 60 |
| Rental agreements | 60 |
| Social assistance decisions | 45 |
| Leave approvals | 45 |
| Committee meeting minutes | 42 |
| Monthly attendance reports | 36 |
| Municipal council meeting agendas | 24 |
| Municipal council meeting minutes | 24 |
| Municipal council resolution files | 24 |
| Inventory records | 18 |
| Contract amendments | 12 |

## Evidence tiers

| Tier | Function | Examples |
|---|---|---|
| Tier 1 — background/noise | Normal municipal business that forces evidence discipline | council meetings, attendance, invoices, tax decisions, public events, social assistance, maintenance records |
| Tier 2 — suspicious pattern | Repeated anomalies that suggest collaboration or improper logistics | unusual procurement, vague delivery notes, repeated electronics purchases, mayor pressure, non-standard routing, references to `nina.d` |
| Tier 3 — mission-critical | Evidence that supports operational conclusions and final-objective transition | mayor involvement, `nina.d` significance, FPV component/facility hints, location/access/network/credential material |

## Required seeded themes

The generated corpus must include:

- normal municipal operations across all years;
- benign unrelated documents in large quantity;
- several suspicious procurement/logistics anomalies;
- indirect `nina.d` references;
- evidence of mayor involvement built from multiple fragments;
- FPV-related procurement clues without a single early full reveal;
- late material supporting final objective location/access context;
- material enabling students to distinguish confirmed facts from hypotheses.

## Open content-generation items

The original roughly 90 MB generator design remains historical source context. The accepted v3 **deployed subset** contains 1,461 historical files (68,494,174 bytes) per forest plus one distinct marker, not 1,950 full-generator files. Final per-document Tier 2/Tier 3 evidence mapping and camera/facility clues are **not verified** by file counts. Keep external source/routing files and actual payload bytes out of this course vault.

## 27 November 2026 implementation reconciliation

**Deployed subset (27 November):** 1,461 historical files / 68,494,174 bytes per forest; 16 central SMB shares plus one protected validation marker, 123 subdirectories beneath 16 share roots. Source routing manifest counted 1,650 candidate records: 1,321 READY, 187 HOLD, 142 ADMIN_ONLY; accepted file exclusions 187 HOLD + 2 date exclusions (189 total). These denominators differ from the original 1,634-PDF/1,950-file generator statistics. The actual special culture share on `PLS-KUL-01` is **separate** from central `Kultura`.

Virtual endpoint realism per forest: 363 file placements over ten workstations/twelve profiles (148 media, 196 ordinary EML, 19 dedicated Culture share files), with 15 intentional Dominika duplicate mail placements; Elena physical ROZ adds 19 further EML placements. Source has 200 unique email messages, which is not the same as deployed placement count. Per-syndicate parity was scoped and accepted; do not infer all `nina.d`, camera, FPV location or access materials are planted from counts alone.
