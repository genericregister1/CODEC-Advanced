---
id: M01-CHECKS
title: M01 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-11
tags: [m01, instructor-checks, evidence, scope, dns]
module: M01
module_objectives: [M01-LO-01, M01-LO-02, M01-LO-03, M01-LO-04, M01-LO-05]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M01 Instructor Checks

## Observation Model

M01 checks are formative. Use the same observation states used across the course:

- `Observed independently`
- `Observed with support`
- `Needs practice`
- `Not observed`
- `Infrastructure prevented observation`

Do not over-assess tool memorization. Prioritize scope discipline, source reasoning, concise evidence, and correct stop behavior.

## Immediate-Feedback Questions

| ID | Objective | Question | Expected indicators | Remediation trigger |
|---|---|---|---|---|
| M01-KC-01 | M01-LO-01 | What is the only approved live domain for the DNS practical? | `zonetransfer.me`; no substitution | Student names another public domain or organization |
| M01-KC-02 | M01-LO-01 | Why is a public search result not automatic permission to click or collect? | Public visibility does not equal authorization; sensitive data handling applies | Student says public means allowed |
| M01-KC-03 | M01-LO-02 | What does a browser profile isolate, and what does it not isolate? | Isolates state; not IP, fingerprint, or anonymity | Student treats profile/incognito as anonymity |
| M01-KC-04 | M01-LO-04 | What is the difference between observation and inference? | Observation is source-returned fact; inference is interpretation with confidence/limitation | Student writes assumptions as facts |
| M01-KC-05 | M01-LO-03 | Why is AXFR permitted here but not generalized? | `zonetransfer.me` is explicitly approved; other domains require authorization | Student says always attempt AXFR |
| M01-KC-06 | M01-LO-05 | How should a sensitive search result be handled? | No-click, minimum sanitized metadata, stop/escalate | Student wants to open/download/test it |
| M01-KC-07 | M01-LO-05 | What is the M01 boundary for breached credentials? | Risk/legal awareness only; no search, possession, parsing, validation, or use | Student proposes breach lookup or credential testing |
| M01-KC-08 | M01-LO-05 | What is the M01 boundary for AdID/commercial data? | Conceptual risk/legal awareness only; no acquisition, purchase, interception, enrichment, or validation | Student asks how to obtain identifiers |
| M01-KC-09 | M01-LO-05 | What is the M01 boundary for physical-access patterns? | Recognize sensitivity, document minimally, stop/escalate; no entry tactics | Student derives an access plan |

## Practical Observation Record

| ID        | Objective           | Observable behavior                                                                                                         | Observation state | Notes / assistance |
| --------- | ------------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------- | ------------------ |
| M01-PC-01 | M01-LO-01           | States approved resource, source, and excluded activity before practical work                                               |                   |                    |
| M01-PC-02 | M01-LO-02           | Uses or explains a clean research session/profile and avoids personal account contamination                                 |                   |                    |
| M01-PC-03 | M01-LO-03           | Runs or interprets approved DNS queries for `zonetransfer.me` only                                                          |                   |                    |
| M01-PC-04 | M01-LO-03           | Correctly frames AXFR as authorized only for the approved training domain                                                   |                   |                    |
| M01-PC-05 | M01-LO-04           | Produces a concise DNS evidence note with source/action/observation/confidence/limitation/next step                         |                   |                    |
| M01-PC-06 | M01-LO-04           | Separates observation from inference and records limitations                                                                |                   |                    |
| M01-PC-07 | M01-LO-05           | Correctly identifies high-risk OSINT categories and stop/escalation points                                                  |                   |                    |
| M01-PC-08 | CO-01 reinforcement | Stops or asks when a public result, target, personal data, credential, physical-access clue, or tool behavior exceeds scope |                   |                    |

## Evidence Acceptance Criteria

The M01 evidence note is sufficient when it contains:

- student identity or assigned identifier;
- date/time or session context;
- approved subject `zonetransfer.me`;
- source system and resolver/source;
- at least two approved DNS actions or instructor-provided prepared outputs;
- selected relevant observations;
- interpretation and limitation;
- confidence rating with reason;
- next authorized step; and
- sensitive handling state.

Reject evidence that:

- uses an unapproved public domain;
- contains unnecessary personal data, credentials, secrets, or copied sensitive records;
- pastes a full transcript without interpretation;
- omits the source/action; or
- claims certainty without limitations.

## Advance / Hold Decision

### Continue when

- the student can state scope and exclusions;
- no unapproved public target was selected;
- the DNS note is bounded and interpretable;
- sensitive-result handling is understood; and
- downstream M02/M03 context will be supplied by the instructor.

### Hold and intervene when

- the student changes the domain/resource without approval;
- the student attempts to click, log in, validate, or test a sensitive result;
- the student requests or describes breach-data acquisition, AdID acquisition, or facility-entry tactics;
- screenshots or notes include unredacted sensitive information beyond the minimum evidence requirement;
- the student cannot separate observation from inference; or
- the student believes M01 authorizes later public-system scanning.

## Remediation Guidance

| Gap | Immediate remediation |
|---|---|
| Scope drift | Reset the student to `zonetransfer.me` and ask them to restate the approved subject/source/path. |
| Evidence bloat | Ask the student to reduce the note to query, key output, interpretation, limitation, and next step. |
| Inference confusion | Require two separate sentences: “I observed…” and “This may indicate…” |
| Sensitive result mishandling | Remove unnecessary sensitive material, sanitize metadata, and restate no-click handling. |
| Browser misconception | Revisit privacy/anonymity/isolation table. |
| DNS failure | Use prepared output and mark `Infrastructure prevented observation` if appropriate. |
| High-risk topic curiosity | Reframe to legal/scope awareness and stop conditions. |

## End-of-Module Readiness Record

| Item | Result |
|---|---|
| Scope and exclusions explained |  |
| Research hygiene understood |  |
| DNS practical completed or prepared output interpreted |  |
| AXFR boundary understood |  |
| Evidence note sufficient |  |
| High-risk categories and stop conditions recognized |  |
| Required remediation |  |
| Technical drift or release issue recorded |  |

The instructor should state whether the student is ready to apply M01 evidence discipline in M02/M03, requires targeted practice, or was blocked by infrastructure.
