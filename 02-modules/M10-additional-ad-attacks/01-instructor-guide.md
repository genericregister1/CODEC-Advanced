---
id: M10-INSTRUCTOR
title: M10 Instructor Guide
type: instructor-guide
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [instructor-guide, active-directory, ad-cs, esc1, patch-state, lab-03]
module: M10
---

# M10 Instructor Guide

> [!danger] Instructor-only
> This guide describes intended M10 attack-path objects, validation boundaries, and stop conditions. Do not include it in student exports.

## Instructor Preparation

Before delivery, the instructor must:

- read [[02-modules/M10-additional-ad-attacks/00-module-overview|M10 Module Overview]], [[02-modules/M10-additional-ad-attacks/02-student-notes|M10 Student Notes]], [[02-modules/M10-additional-ad-attacks/03-lab-integration|M10 Lab Integration]], [[02-modules/M10-additional-ad-attacks/04-instructor-checks|M10 Instructor Checks]], and [[02-modules/M10-additional-ad-attacks/05-references|M10 References]];
- validate LAB-03 using [[../../03-labs/LAB-03-play-ground/03-validation-checklist|LAB-03 Validation Checklist]];
- confirm that AD CS is installed, running, isolated, and unchanged from the approved lab baseline;
- confirm that the M10 course-control objects exist and are not accidentally introduced before M10;
- confirm that the assigned certificate workflow remains placeholder-governed in all student-facing material;
- confirm that the approved primary validation identity is `g.fring` and that `j.pinkman` is reserved for optional instructor comparison;
- prepare a clean evidence-root path for M10 outputs and screenshots;
- decide whether the optional patch-state triage card will be assigned; and
- refresh the Part 2 vulnerability references before delivery.

Do not resolve practical ESC1 placeholders in repository source. Resolved operational values belong only in cadre-controlled rehearsal notes or live instructor direction.

## Required Environment State

M10 assumes LAB-03 already contains the following course-control objects for the whole LAB-03 lifecycle:

```text
m10.certuser
CODEC-M10-Cert-Enrollers
CODEC-M10-UserAuth
```

These objects are intentionally outside the Breaking Bad scenario naming pattern. Use that difference as a teaching point: they are M10 control objects, not normal scenario identities.

The M10 identity model is:

| Role | Identity or object | Use |
|---|---|---|
| Requester | `m10.certuser` | Low-privileged account used only for the approved M10 certificate workflow |
| Enrollment gate | `CODEC-M10-Cert-Enrollers` | Controlled group that grants the intended requester access to the template |
| Template | `CODEC-M10-UserAuth` | Deliberately vulnerable training template for the ESC1 case study |
| Primary validation identity | `g.fring` | Approved identity for the core proof |
| Comparison identity | `j.pinkman` | Optional instructor-directed comparison only |

The lab must support this explanation:

```text
m10.certuser does not know g.fring's password.
m10.certuser does not crack g.fring's hash.
m10.certuser does not reuse g.fring's existing credential material.
m10.certuser does not use M09 ticket-forgery material.
The certificate infrastructure issues authentication material that can represent g.fring.
```

## Time-Boxed Delivery Flow

| Segment | Time | Method | Instructor action | Student activity |
|---|---:|---|---|---|
| M09 handoff and M10 boundary | 10 min | Discussion | Connect M09 credential/ticket material to M10 certificate issuance; restate stop conditions | State what M09 proved and what M10 changes |
| AD CS identity-trust model | 15 min | Instruction | Explain certificates as identity material and AD CS as part of the identity control plane | Answer immediate-feedback questions |
| ESC and ESC1 model | 15 min | Instruction / whiteboard | Define ESC labels, ESC1 conditions, and common misconceptions | Identify the three required ESC1 properties |
| LAB-03 M10 setup and safety | 20 min | Brief / check | Introduce `m10.certuser`, `CODEC-M10-UserAuth`, `g.fring`, optional `j.pinkman`, evidence handling, and stop boundary | Record requester/target distinction |
| Controlled ESC1 validation | 20 min | Guided practice | Direct the placeholder workflow and watch for scope expansion | Execute only directed placeholders |
| Evidence and optional comparison | 15 min | Practical / debrief | Validate evidence, optionally show `j.pinkman` comparison, and enforce stop condition | Record evidence and interpretation |
| Patch-state briefing | 15 min | Briefing | Use selected current/historical examples to show patch-state reasoning | Extract component, exposure, prerequisite, impact, patch, evidence, boundary |
| M11 handoff | 10 min | Review | Ask readiness questions and connect M10 to M11 | Classify method families and state excluded actions |

### Compression guidance

If schedule pressure occurs, preserve:

1. M09-to-M10 distinction;
2. AD CS as identity material;
3. three ESC1 properties;
4. controlled `g.fring` validation;
5. evidence and stop condition; and
6. patch-state mental model.

Compress optional comparison and optional patch-state triage first.

## Segment Guidance

### 1. M09 handoff and M10 boundary

Use this board phrase:

```text
M09: Use exposed or forged authentication material.
M10: Get the environment to issue new authentication material.
```

Ask students to explain why hashes, Kerberos keys, tickets, and `NTDS.dit` material are sensitive. Then extend the model: a certificate can also become authentication material when domain services trust the mapping.

Boundary emphasis:

- M10 does not begin broad post-exploitation.
- M10 does not authorize arbitrary certificate requests.
- M10 does not modify CA or template state.
- M10 does not perform relay, persistence, or pivoting.

### 2. AD CS identity-trust model

Teach only the PKI detail required for the practical decision. Students do not need full CA administration.

Core concept:

```text
A certificate can be identity material.
```

Required explanation:

- AD CS can issue certificates in a Windows domain.
- Certificate templates define intended issuance conditions and purposes.
- Some issued certificates can be accepted for authentication.
- If issuance controls are wrong, the problem can become an Active Directory access problem.

### 3. ESC and ESC1 model

Define `ESC` as a certificate-service escalation pattern label. Avoid overloading students with the entire ESC taxonomy.

The M10 ESC1 case requires students to recognize this combination:

| Condition | Student language |
|---|---|
| Authentication-capable template | The issued certificate can be accepted as identity material |
| Requester can supply identity | The requester can ask for a different identity |
| Low-privileged enrollment path | The wrong requester can obtain the certificate |

Use this phrase:

```text
ESC1 is not about one weak password. ESC1 is about unsafe identity issuance.
```

### 4. LAB-03 setup and stop conditions

Introduce the lab objects only when M10 begins.

Approved practical scope:

```text
Requester:          m10.certuser
Template:           CODEC-M10-UserAuth
Primary identity:   g.fring
Optional identity:  j.pinkman, instructor-directed only
```

Stop condition:

```text
Certificate-based authentication as the approved identity was demonstrated, evidenced, explained, and stopped.
```

Instructor must stop students immediately if they attempt to:

- request certificates for unassigned identities;
- target `Administrator`, `krbtgt`, service accounts, or unrelated scenario users;
- modify the CA or template;
- perform relay or coercion;
- use the issued certificate for unrelated access;
- export or paste raw private key/PFX/certificate/ticket content into notes; or
- continue into M11-style operations.

### 5. Controlled ESC1 workflow

Keep the workflow deliberately narrow:

```text
1. Confirm the assigned requester identity.
2. Identify the assigned certificate template.
3. Confirm the template risk properties.
4. Request certificate material for the approved identity.
5. Use the issued certificate for one approved validation action.
6. Record evidence.
7. Stop.
```

Use the exact placeholders from the student notes:

```text
<PLACEHOLDER - CONFIRM M10 CERT REQUESTER CONTEXT>
<PLACEHOLDER - ENUMERATE OR DISPLAY CODEC-M10-USERAUTH TEMPLATE>
<PLACEHOLDER - REQUEST CERTIFICATE FOR APPROVED IDENTITY>
<PLACEHOLDER - AUTHENTICATE USING ISSUED CERTIFICATE MATERIAL>
<PLACEHOLDER - APPROVED G.FRING VALIDATION ACTION>
```

Do not replace these placeholders in course source.

### 6. Evidence and optional comparison

Required evidence fields:

| Field | Required value |
|---|---|
| Source system | Approved student source system |
| Requester | `m10.certuser` |
| Template | `CODEC-M10-UserAuth` |
| Requested identity | `g.fring` or instructor-approved identity |
| Validation target | Instructor-approved LAB-03 target |
| Result | Success, failure, or controlled partial result |
| Sensitive artifact reference | File path or placeholder reference only |
| Interpretation | Why this proves certificate-based identity substitution |
| Stop note | Confirmation that no further action was taken |

Optional comparison:

```text
<PLACEHOLDER - OPTIONAL J.PINKMAN COMPARISON DEMONSTRATION>
```

Use `j.pinkman` only to show that the issue is not tied to `g.fring`. Do not turn the comparison into a second full student practical unless the cohort is ahead, the core proof is complete, and the stop condition remains enforceable.

### 7. Patch-state briefing

Part 2 is informational. It teaches current-vulnerability reasoning, not exploit execution.

Use this mental model:

```text
Component:
What product, service, or protocol is affected?

Exposure:
Can the relevant interface be reached from the approved source?

Precondition:
What version, role, configuration, or user state is required?

Impact:
What could happen if the condition is present?

Patch or hardening:
What update, mitigation, registry setting, service change, or policy reduces the risk?

Evidence:
What observation supports the conclusion without running an uncontrolled exploit?
```

Current examples may include the cases in [[02-modules/M10-additional-ad-attacks/05-references|M10 References]], but validate dates, vendor status, affected versions, and mitigations before delivery.

Optional activity:

```text
<PLACEHOLDER - M10 PATCH-STATE TRIAGE CARD>
```

This is optional enrichment. Do not grade it as defender-course performance.

### 8. M11 handoff

Close with this transition:

```text
M10:
What other AD attack paths exist, and what evidence decides whether they apply?

M11:
How do we operate after access exists, especially when reachability is limited?
```

Confirm students can state that M11 owns pivoting, tunneling, persistence boundaries, cleanup, and restoration.

## Key Teaching Points

- AD CS is part of the Active Directory identity control plane when certificates can be used for authentication.
- ESC1 is a template and enrollment trust failure, not a password weakness.
- The requester identity and the represented identity are different.
- A successful ESC1 proof does not authorize arbitrary certificate collection.
- Evidence should prove the trust failure, not expose reusable authentication material.
- Patch-state analysis is evidence work; exploit names are not evidence.
- Optional current-vulnerability examples require delivery-time validation.
- M10 stops before pivoting, persistence, and broad post-exploitation.

## Demonstrations

### Demonstration 1 — ESC1 controlled validation

**Purpose:** Demonstrate that a controlled low-privileged requester can obtain authentication material for an approved identity through an unsafe certificate template.

**Setup:** LAB-03 validated; `m10.certuser`, `CODEC-M10-Cert-Enrollers`, `CODEC-M10-UserAuth`, and approved validation identity confirmed.

**Steps:** Use only the preserved student placeholders and live instructor direction. Do not publish resolved syntax in course source.

**Expected result:** The resulting authentication context reflects the approved identity rather than the requester.

**Stop condition:** Evidence collected and interpreted; no further access use.

**Troubleshooting:** Use [[assets/demonstrations/m10-fallback-output-map|M10 Fallback Output Map]]. If the lab cannot support the proof safely, switch to instructor-provided sanitized output and require students to interpret the same evidence fields.

### Demonstration 2 — Optional `j.pinkman` comparison

**Purpose:** Reinforce that the risk is not tied to one specific account.

**Setup:** Complete core `g.fring` proof first.

**Steps:** Use the optional comparison placeholder only when the instructor directs it.

**Expected result:** Students explain that the unsafe property is identity selection through the template.

**Stop condition:** Single comparison observation complete; do not expand to arbitrary identities.

### Demonstration 3 — Patch-state briefing

**Purpose:** Show how recent/historical AD-relevant vulnerability examples are triaged without exploit execution.

**Setup:** Refresh references and select two to four cases that match the current delivery date.

**Steps:** For each case, extract affected component, exposure, prerequisite, impact, patch/mitigation question, safe evidence, and course boundary.

**Expected result:** Students understand why a patched Server 2022 lab is not a failed exploit demo; it is evidence that patch state matters.

**Stop condition:** No public PoC review, no exploit execution, no downgrade, no service weakening.

## Questions to Ask

Use [[02-modules/M10-additional-ad-attacks/04-instructor-checks|M10 Instructor Checks]]. Priority questions:

1. What makes a certificate identity material in this module?
2. What three properties make ESC1 meaningful here?
3. Why does `m10.certuser` not need `g.fring`'s password?
4. What evidence proves the resulting identity context?
5. Why is a famous exploit name not enough for Part 2?
6. Where does M10 stop and M11 begin?

## Safety and Authorization

Restate the boundary immediately before the practical:

- assigned LAB-03 environment only;
- assigned requester only;
- approved identity only;
- approved validation action only;
- no arbitrary identities;
- no CA/template modification;
- no relay;
- no persistence;
- no pivoting;
- no public exploit execution in Part 2; and
- no sensitive material in general notes.

## Lab Launch and Debrief

Use [[02-modules/M10-additional-ad-attacks/03-lab-integration|M10 Lab Integration]] for environment requirements. The authoritative lab reference is [[../../03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 Quick Reference]] for students and [[../../03-labs/LAB-03-play-ground/03-validation-checklist|LAB-03 Validation Checklist]] for cadre.

Debrief prompts:

- What did the requester control?
- What did the requester not know?
- What did the CA issue?
- What identity did the validation prove?
- Why does the result differ from password cracking?
- Why does the result differ from hash reuse?
- Why does the result differ from ticket forgery?
- Why did we stop?

## End-of-Module Review

Mark the module complete when students can:

- state the M10 operating boundary;
- explain certificates as authentication material;
- identify the ESC1 properties;
- complete or interpret the controlled validation;
- record evidence without raw sensitive material;
- explain patch-state applicability; and
- state the M11 handoff.
