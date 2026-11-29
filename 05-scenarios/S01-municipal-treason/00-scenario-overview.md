---
id: S01-DOC-002
title: S01 Scenario Overview
type: scenario-overview
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, municipal-treason, phase-2, overview]
scenario: S01
---

# S01 — Municipal Treason

## Executive concept

**Municipal Treason** is a fictional wartime cyber-operations scenario set in Slovakia during an ongoing armed conflict with the hostile state **Occasus**. NATO Article 5 has been activated. The Zvolen region, including Pliešovce, was occupied by hostile forces and subsequently liberated by NATO and the Slovak Armed Forces. The post-liberation security environment remains unstable while Slovak authorities restore rule of law, public confidence, essential services, and effective local governance.

State authorities have credible indications that one or more people associated with the fictionalized Pliešovce municipal government and possessing legitimate municipal access may be assisting hostile activity. Students operate as three authorized military cyber-operations syndicates conducting a covert technical assessment of their assigned isolated copy of the municipal enterprise.

Pass 2/Pass 4 establish an evidence-led insider model: `stefan.sykora` is the main culprit, but students should reach that conclusion through accumulated evidence rather than a single obvious clue. Other officials may appear as ambiguous, supporting, negligent, or compromised figures depending on the discovered record.

## Mission

Conduct a covert, authorized cyber assessment of the assigned Pliešovce municipal enterprise to develop the digital and organizational terrain, obtain access without pre-provided domain credentials, identify and validate security weaknesses and identity relationships, determine the extent to which hostile actors could control municipal systems including Active Directory, collect technically and operationally relevant evidence concerning possible hostile assistance, and report findings in support of the wider stabilization and defensive operation while maintaining scope, safety, and evidentiary discipline.

## Desired end states

### Mission end state

The syndicate has produced a defensible technical picture of the assigned municipal enterprise, identified material weaknesses and security relationships, preserved relevant evidence, distinguished confirmed facts from hypotheses, and provided useful reporting to the wider operation.

### Technical opportunity

A capable syndicate can progress from a non-credentialed fake-Internet starting position through public/digital terrain discovery, a controlled local radio/Wi-Fi access chain, internal service and identity discovery, post-compromise enumeration, deliberately designed identity/delegation relationships, and ultimately **validated domain-level compromise of its own `pliesovce-X.reb` Active Directory instance**.

A separate Linux-hosted public municipal VPS/CMS exists in the fake-Internet realm. It is not domain joined and is the Day-8 reconnaissance / Day-10 M13/M14 application target. It is not the same function as the radio-control access chain.

### Educational end state

Students should be able to demonstrate disciplined target development, host/service/web/AD enumeration, identity and ACL reasoning, evidence preservation, adaptation after the Day-9 instructional pause, coordination with the supported element and exercise-control roles, scope discipline, and impact-focused reporting even if every intended technical state is not reached.

## Supported delivery profile

| Day | S01 state |
|---|---|
| 7 | Scenario introduction after M12; syndicate assignment, ROE, public `pliesovce-X.reb` URL and common simulated municipal location are disclosed. |
| 8 | S01 operational start: public reconnaissance and authorized terrain/RF discovery; end-of-day state becomes the mandatory pause source. |
| 9 | **S01 paused.** Student range access suspended; trigger/progression processing frozen; M13/M14 run in LAB-05. |
| 10 | Resume preserved Day-8 state; public VPS/CMS becomes the bridge for applying M13/M14. Successful scenario work can expose the syndicate Wi-Fi credential and a default-domain-credential hint. |
| 11–14 | Internal/radio/AD progression and coordination opportunities. Exact attack-path and inject control belongs to Pass 2. |
| 15 | Final domain-impact validation/reporting transition and controlled convergence onto a separate non-AD final objective. Municipal A/B/C AD instances remain isolated. |
| 16 | Final authorized objective support, reporting, briefing, handback, and Phase 2 AAR within the POI. |

## Starting state and disclosure

Students begin without pre-provided domain credentials or an internal network map. The initial lead is the assigned public/fake-Internet municipal presence plus the approved geographic/organizational context. Students are not told the intended user, host, ACL, service, vulnerability, or internal path.

## Scope boundary

S01 is limited to approved isolated range resources. Other syndicates, management/orchestration networks, infrastructure administrative systems, real Internet targets, and real Pliešovce systems are out of scope. The real municipality and real personnel are not targets; supplied identities and organizational data are treated as fictional scenario content.

## Supporting-element concept

S01 requires tasking/operations authority, intelligence/support capacity, effect/access support where later designed, and non-fictional range/cadre control. Detailed scripts, release conditions, and exact supporting-element behaviors belong to Pass 2.

## Selection gate

S01 may be selected for delivery only when the cohort binds an approved scenario version, compatible range-contract version, external range implementation release, validation record, student-package build, staffing, supported-element liaison, and Phase 2 go decision.

## Pass 4 artifact model

Concrete in-world content is controlled through the S01 artifact layer. The CODEC repository contains artifact manifests, representative samples, placement expectations, validation-marker control, and rehearsal/review checklists. Large corpora, actual deployed CMS data, generated A/B/C secrets, and final-objective device implementation may remain external range/content artifacts until rehearsal and validation.

## 27 November 2026 implementation reconciliation

The wartime stabilization fiction, `stefan.sykora` cadre-only culpability, CO-16 and scheduled Days 8–16 remain unchanged. Accepted three-forest virtual/physical enterprise implementation is not proof of the separately required CMS, RF entitlement, Day-9 pause/restart, tiered mission clues, combined final facility or full cohort rehearsal. The later Windows clue is an approved **mailbox-based instructional transition**, not the previous mandatory deterministic name-resolution event. Exact path/rights and all exceptions remain excluded from student release; see the cadre as-built record.
