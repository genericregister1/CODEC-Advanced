---
id: M01-REFS
title: M01 References
type: references
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-11
tags: [m01, references, osint, dns, search, evidence]
module: M01
---

# M01 References

## Source Authority

M01 uses this authority order:

1. `00-course/` course policy, objectives, delivery, evidence, student requirements, and glossary.
2. `01-program/` timing, sequence, POI activity, module catalog, and traceability.
3. Root authoring and presentation standards.
4. M04 `0.9.0` as the structural and instructional benchmark.
5. Owner-approved M01 source notes and clarification decisions.
6. Approved public training resources for delivery.
7. Official or primary technical documentation for tool behavior where needed.

External sources do not override course policy, scope, timing, terminology, or delivery decisions.

## Internal Sources

| Source | Version/date | Use in module |
|---|---|---|
| [[../../00-course/course-objectives#CO-02 — Information Gathering, Validation, and Communication\|CO-02]] | 0.9.0 | Primary objective |
| [[../../00-course/course-objectives#CO-01 — Authorization, Safety, and Scope Discipline\|CO-01]] | 0.9.0 | Reinforced scope and evidence discipline |
| [[../../00-course/course-policies\|Course Policies]] | 0.9.0 | Authorization, restricted activity, evidence, sensitive data, and stop-work rules |
| [[../../00-course/assessment-strategy\|Assessment Strategy]] | 0.9.0 | Formative observation and completion model |
| [[../../00-course/glossary\|Glossary]] | 0.9.0 | Course terminology for source, target, scope, and evidence |
| [[../../01-program/program-of-instruction#Day 02 — M01 Information Gathering, M02 File Transfers, M03 Scanning and Enumeration\|Day 2 POI]] | 0.9.0 | `P1-M01-01` allocation and sequence |
| [[../../01-program/module-catalog\|Module Catalog]] | 0.9.0 | M01 placement and 1.5-hour planning allocation |
| [[../../01-program/course-traceability-matrix\|Course Traceability Matrix]] | 0.9.0 | CO-02 mapping and evidence relationship |
| [[../../04-assessments/evidence-requirements\|Evidence Requirements]] | 0.9.0 draft/in-review dependency | Course evidence baseline |
| [[../../04-assessments/reporting/lightweight-evidence-report\|Lightweight Evidence Report]] | 0.9.0 draft/in-review dependency | General student evidence structure |
| [[../../06-resources/shared-quick-reference/google-search-operators-safe-reference\|Google Search Operators Quick Reference]] | 0.9.0 | Course-wide search-operator reference converted from M01 notes |
| [[../M00-course-introduction/00-module-overview\|M00 — Course Introduction]] | 0.9.0 | Prerequisite operating discipline |
| [[../M02-file-transfers/00-module-overview\|M02 — File Transfers]] | 0.9.0 | Downstream handoff |
| [[../M03-scanning-and-enumeration/00-module-overview\|M03 — Scanning and Enumeration]] | 0.9.0 | Downstream handoff and contrast with active scanning |
| [[../M04-exploitation-basics/00-module-overview\|M04 — Exploitation Basics]] | 0.9.0 | Benchmark structure and evidence language |

## Owner-Provided Source Material

| Source | Use in module | Handling note |
|---|---|---|
| `Info Gathering/INFORMATION GATHERING.md` | Primary M01 topical source | Reworked to fit 90 minutes and course safety boundaries |
| `Info Gathering/GD.pdf` | Source for Google search-operator quick reference | Converted to Markdown; raw PDF must not be retained in repo |
| `Info Gathering/*.png` | Conceptual screenshots for physical/social/ADINT/breach/email examples | Imported for manual review and sanitization before `1.0.0`; not assumed student-safe |
| `M01-REWORK.md` | Owner decisions and approved scope changes | Governs inclusion of conceptual ADINT, physical OSINT, access-pattern awareness, raw screenshot retention, and upstream edits |

## Approved Delivery Resources

| Resource | Use in module | Validation note |
|---|---|---|
| `zonetransfer.me` | DNS practical and authorized AXFR demonstration | Revalidate availability and expected behavior before delivery |
| Public DNS resolver selected by instructor | Reproducible DNS queries | Record resolver in examples/evidence |
| Certificate-transparency source selected by instructor | CT lookup demonstration | Prepare fallback output in case of service drift |
| Search engine selected by instructor | Operator demonstration | Use placeholders or approved domains only |
| Wappalyzer / BuiltWith / Shodan | Technology/public-index concept | Instructor-led only; use approved or pre-captured examples |

## Primary Technical Reference Candidates

These sources are useful for validation and instructor preparation. Revalidate exact behavior before delivery.

| Source | Use in module | Validation note |
|---|---|---|
| BIND `dig` manual / local `man dig` | DNS query syntax and output interpretation | Delivered Kali image owns exact local behavior |
| DNS standards and operational references | Record-type concepts and limitations | Keep student content practical rather than standards-heavy |
| Certificate Transparency project documentation | CT purpose and log behavior | CT interfaces and search output can change |
| Google Search help / Search Central | Search operator behavior | Search operators and result behavior are version-sensitive |
| Exploit-DB / GHDB | Google dorking category awareness | Use course-wide sanitized quick reference; do not use as unrestricted live hunting authority |
| Browser vendor documentation | Profile, privacy, tracking, and WebRTC controls | Cohort browser version owns exact UI path |

## Version-Sensitive Notes

- Search engines change operator support and ranking behavior. Teach operator structure and evidence handling rather than fixed results.
- `zonetransfer.me` is a public training domain and can be unavailable or changed by its maintainers. Prepare fallback output.
- Public DNS resolvers can cache, filter, synthesize, or withhold answers. Record resolver/source.
- CT logs can contain expired, historical, test, or unrelated names. CT observations are leads, not proof of live assets.
- Wappalyzer, BuiltWith, and Shodan output may be inferred, stale, account-bound, or incomplete.
- Raw screenshots require manual review and sanitization before delivery or student export approval.

## Revalidation Triggers

Revalidate M01 when:

- the approved public resource list changes;
- `zonetransfer.me` behavior changes;
- the Kali DNS tooling version changes materially;
- classroom internet, DNS, or search access changes;
- search-engine operator support changes;
- the converted Google search-operator reference is edited;
- screenshot sanitization status changes;
- course evidence requirements or sensitive-data handling rules change;
- M02/M03 handoff wording changes; or
- repository validators/export tooling change.

## Controlled Placeholder Register

| Placeholder | Required value | Owner | Resolve before |
|---|---|---|---|
| `<APPROVED_RESOLVER>` | Resolver to use in examples and evidence | Chief instructor / technical lead | Delivery rehearsal |
| `<AUTHORITATIVE_NS_FOR_ZONETRANSFER_ME>` | Name server selected for AXFR demonstration | Chief instructor / technical lead | Delivery rehearsal |
| `<CT_SOURCE>` | Certificate-transparency source used during delivery | Chief instructor | Delivery rehearsal |
| `<SOURCE_SYSTEM>` | Student source system identifier | Cohort environment brief | Student delivery |
| `<STUDENT_NAME>` | Student or assigned identifier for evidence note | Student / cadre | Evidence checkpoint |
| `<LOCAL_DATE_TIME>` | Local session timestamp | Student | Evidence checkpoint |
