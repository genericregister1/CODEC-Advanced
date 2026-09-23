---
id: M10-CHECKS
title: M10 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [instructor-checks, active-directory, ad-cs, esc1, evidence]
module: M10
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M10 Instructor Checks

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M10-KC-01 | What is the key difference between M09 and M10? | M09 used exposed/forged authentication material; M10 can show new authentication material issued by the environment. | Student describes M10 as merely another password or ticket exercise. |
| M10-KC-02 | Why can AD CS affect Active Directory identity trust? | Certificates can represent identities and may be accepted for authentication by domain services. | Student treats certificates only as web/TLS encryption objects. |
| M10-KC-03 | What does `ESC1` mean in this module? | A known AD CS escalation pattern involving unsafe certificate template enrollment and requester-supplied identity. | Student treats ESC1 as a tool name or as full CA compromise. |
| M10-KC-04 | What three properties make the approved ESC1 case meaningful? | Authentication-capable certificate, requester-supplied identity, and low-privileged enrollment path. | Student identifies only one property or says “AD CS exists.” |
| M10-KC-05 | Why does `m10.certuser` not need `g.fring`'s password? | The CA/template issues new authentication material that represents the approved identity. | Student says the requester cracked, guessed, reused, or stole `g.fring`'s password. |
| M10-KC-06 | What evidence proves the ESC1 result? | Requester, template, requested identity, resulting identity context, validation target category, result, interpretation, and stop note. | Student points only to command completion or stores raw sensitive material. |
| M10-KC-07 | What must students not do after validation? | No arbitrary identities, no CA/template modification, no relay, no persistence, no pivoting, no broad post-exploitation. | Student attempts or proposes expanding the proof. |
| M10-KC-08 | Why is Part 2 briefing-level? | Patch state, hardening, exposure, prerequisites, and vendor mitigations decide applicability; the module does not execute public exploits. | Student frames Part 2 as a failed exploit lab or wants to downgrade systems. |
| M10-KC-09 | Why is a famous exploit name not evidence? | Evidence comes from component, version, role, exposure, prerequisite, and mitigation state. | Student assumes applicability from name or CVSS score alone. |
| M10-KC-10 | Where does M10 stop and M11 begin? | M10 stops after controlled validation and briefing; M11 owns pivoting, tunneling, persistence boundaries, cleanup, and restoration. | Student begins M11-style planning without authorization. |

## Practical Observation Checks

### ESC1 controlled validation

Observe:

- [ ] Student confirms the assigned requester context.
- [ ] Student distinguishes requester identity from requested identity.
- [ ] Student identifies the assigned template.
- [ ] Student identifies the three ESC1 properties in the template evidence.
- [ ] Student uses only the instructor-approved workflow.
- [ ] Student requests only the approved primary identity unless instructed otherwise.
- [ ] Student validates the resulting identity context through one approved action.
- [ ] Student records evidence without raw private key/PFX/certificate/ticket/secret material.
- [ ] Student stops after validation.

Evidence accepted:

- completed [[assets/exercise-files/m10-esc1-evidence-record|M10 ESC1 Evidence Record]];
- screenshot or transcript reference showing placeholder category and identity-context proof, with sensitive material excluded;
- explanation of requester versus represented identity;
- explicit stop note.

### Optional `j.pinkman` comparison

Observe only if the comparison is directed:

- [ ] Student understands the comparison is instructor-directed only.
- [ ] Student does not request arbitrary identities.
- [ ] Student explains that the issue is template identity selection, not one specific account.
- [ ] Student stops after the comparison observation.

### Patch-state briefing

Observe:

- [ ] Student identifies the affected component or feature.
- [ ] Student identifies the impact class.
- [ ] Student identifies prerequisite or access condition.
- [ ] Student identifies patch, hardening, mitigation, or version-state question.
- [ ] Student identifies safe evidence that does not require exploit execution.
- [ ] Student states the course boundary.

Optional evidence accepted:

- completed [[assets/exercise-files/m10-patch-state-triage-card|M10 Patch-State Triage Card]] if assigned;
- class discussion response recorded by instructor;
- short notes entry using the briefing fields.

## Completion Decision

Mark M10 complete when all are true:

- [ ] Student explains the M09-to-M10 transition.
- [ ] Student explains certificates as possible authentication material.
- [ ] Student explains the ESC1 risk pattern.
- [ ] Student identifies `m10.certuser` as requester and `g.fring` as approved primary identity.
- [ ] Student performs or correctly interprets the controlled ESC1 workflow.
- [ ] Student records evidence without reusable authentication material.
- [ ] Student states why the proof differs from password cracking, hash reuse, and ticket forgery.
- [ ] Student stops at the approved endpoint.
- [ ] Student explains patch-state applicability at briefing level.
- [ ] Student explains why Part 2 does not execute exploit code.
- [ ] Student states the M11 handoff boundary.

## Remediation Triggers

Immediate remediation is required when a student:

- treats ESC1 as full CA compromise;
- says the proof depends on knowing or cracking `g.fring`'s password;
- requests or proposes certificates for unassigned identities;
- targets `Administrator`, `krbtgt`, service accounts, or unrelated scenario users;
- attempts CA or template modification;
- attempts relay, coercion, persistence, pivoting, or broad post-exploitation;
- stores raw private keys, PFX content, ticket material, hashes, or secrets in general notes;
- treats Part 2 as permission to download or run public PoC code; or
- cannot explain what evidence supports or rejects vulnerability applicability.

## Optional Expansion Gate

Optional `j.pinkman` comparison or patch-state triage may proceed only when:

- required ESC1 core instruction is complete;
- evidence for the primary validation path is complete or an infrastructure fallback is documented;
- the cohort is on schedule;
- the instructor confirms the scope boundary is understood;
- no student is storing or sharing sensitive material improperly; and
- the activity remains briefing-level or single-comparison only.

Do not use optional expansion to introduce additional ESC paths, public exploit execution, RBCD, relay, pivoting, or persistence.
