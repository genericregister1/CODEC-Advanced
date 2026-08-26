---
id: M01-LABS
title: M01 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m01, lab-integration, approved-public-resources, dns]
module: M01
labs: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M01 Lab Integration

## Laboratory Relationship

M01 has **no dedicated internal course lab**. It uses classroom instruction, approved public resources, and instructor-controlled examples.

| Resource | Relationship | Student-facing? | Notes |
|---|---|---|---|
| `zonetransfer.me` | Approved public training domain for DNS and AXFR demonstration | Yes | Core practical resource |
| Certificate-transparency source | Approved public index for CT concept/practice | Yes, when directed | Use approved domain only |
| Search engine | Search-operator mechanics | Yes, bounded | Use placeholders or approved domains |
| Wappalyzer/BuiltWith/Shodan | Technology/public-index awareness | Instructor-led | No student broad exploration or API setup |
| Source screenshots | Conceptual examples for physical/social/ADINT/breach categories | Cadre review required | Subject to manual sanitization before `1.0.0` |

## Required State

Before delivery, confirm:

- student workstations have internet access appropriate for classroom research;
- `dig` is available on the Kali baseline;
- the selected public resolver and `zonetransfer.me` produce usable results;
- AXFR behavior is rehearsed or fallback output is prepared;
- certificate-transparency access is available or fallback output is prepared;
- browser demonstration uses no personal accounts or private data; and
- raw screenshots selected for delivery are sanitized or approved for the cohort.

## Approved Source Constraints

Students must use:

- their assigned course workstation or instructor-approved classroom system;
- the approved browser/session described in class;
- the exact public resource or domain named by the instructor; and
- the course evidence model.

Students must not substitute another public domain, private person, organization, facility, or account.

## Expected Evidence

M01 requires one concise DNS evidence note. The note should include:

- approved subject: `zonetransfer.me`;
- source system and resolver/source;
- at least two DNS queries;
- selected observations;
- interpretation and limitation;
- confidence level and rationale;
- next authorized step; and
- sensitive handling state.

## Reset and Troubleshooting

M01 does not create lab state requiring reset. Troubleshooting focuses on internet path, DNS resolver behavior, tool availability, and public-source availability.

| Issue | Instructor response |
|---|---|
| `dig` unavailable | Use prepared output or install only if cohort support policy allows it. |
| DNS resolver blocked | Supply a reachable approved resolver or use prepared output. |
| `zonetransfer.me` unavailable | Use prepared output and record `Infrastructure prevented observation`. |
| CT site unavailable | Use prepared screenshot/output or omit CT hands-on without affecting DNS evidence checkpoint. |
| Search engine behavior changes | Demonstrate operator structure rather than exact results. |
| Raw screenshot unsuitable | Use synthetic description; do not display unsanitized material. |

## Alternative Activity

If live internet access fails, the instructor may provide prepared, sanitized DNS output for `zonetransfer.me` and require students to complete the evidence note from that output. Mark the observation state as `Infrastructure prevented observation` if the student could not perform the live query.

## Handoff to M02 and M03

M01 does not produce authoritative target inputs for M02 or M03. Downstream modules use their own instructor-issued source, target, path, account, and stop-condition briefs. M01 contributes research discipline, evidence notation, and public-source boundary awareness.
