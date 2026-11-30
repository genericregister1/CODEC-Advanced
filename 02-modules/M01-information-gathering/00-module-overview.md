---
id: M01-OVERVIEW
title: M01 — Information Gathering
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-24
tags: [information-gathering, osint, evidence, search, dns, certificate-transparency, opsec]
module: M01
phase: phase-1
capability_area: reconnaissance
optional: false
duration_minutes: 90
concept_minutes: 49
demonstration_practice_minutes: 41
delivery_segments_minutes: [7, 8, 8, 5, 13, 18, 7, 8, 12, 4]
primary_course_objective: CO-02
reinforced_course_objectives: [CO-01]
course_objectives: [CO-02, CO-01]
poi_activities: [P1-M01-01]
labs: []
prerequisites: [M00]
enables: [M02, M03, M12, P2-OPS, P2-REPORT]
module_objectives: [M01-LO-01, M01-LO-02, M01-LO-03, M01-LO-04, M01-LO-05]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M01 — Information Gathering

## Purpose

M01 teaches students to gather, validate, and document limited information from approved public sources while maintaining authorization boundaries, source hygiene, and evidence discipline. The module keeps the activity deliberately small: students learn how to ask a bounded research question, use safe public-source methods, separate observation from inference, and preserve a concise evidence note that can be reused later in the course.

M01 is not a full open-source-intelligence course and it is not a real-world targeting exercise. Its practical output is a concise DNS-focused evidence note for an approved training domain, supported by conceptual awareness of higher-risk OSINT categories.

## Operational Relevance

Information gathering is useful only when it is scoped, attributable, and defensible. Later file transfers, scanning, enumeration, exploitation, reporting, final-practical, and scenario work all depend on the same habits introduced here: know the approved subject, know the source, preserve what was observed, describe how it was observed, record limitations, and avoid collecting unnecessary sensitive data.

M01 bridges M00 operating discipline into M02 and M03. It reinforces that public information can still be sensitive, that a search result is not authorization to interact with a system, and that unsupported assumptions should not become operational facts.

## Scope

### Required capability

- Explain the course boundary for authorized public-source information gathering.
- Distinguish passive research, active interaction, and no-click evidence handling.
- Prepare a bounded research session without personal account contamination.
- Explain the difference between privacy, anonymity, and isolation.
- Use a browser-neutral research-hygiene checklist.
- Decode synthetic URL parameters and identify tracking, referral, campaign, and redirect values without clicking unknown links.
- Use approved search operators and public sources only in the directed classroom context.
- Perform a reduced DNS review against `zonetransfer.me` using instructor-approved commands.
- Observe an authorized AXFR demonstration against `zonetransfer.me`.
- Query certificate transparency for approved domains when directed.
- Recognize high-risk information categories: physical OSINT, social OSINT, advertising intelligence, email discovery, breached-credential exposure, sensitive indexed content, and physical-access adversary patterns.
- Produce one concise evidence note with source, action/query, observation, confidence, limitation, and next step.

### Explicit exclusions

- Targeting private individuals.
- Doxxing, harassment, stalking, or unnecessary collection of personal information.
- Credential attacks, password guessing, phishing, credential stuffing, password-reset abuse, or credential validation.
- Possession, parsing, enrichment, redistribution, or validation of breach data.
- Intrusive scanning of public systems or treating public systems as test targets.
- Automated scraping or automated search collection against public sites without explicit approval.
- Clicking, testing, logging in to, or validating sensitive indexed results on public systems.
- Bypassing access controls, exploiting vulnerabilities, or testing public authentication services.
- Acquiring, buying, intercepting, deriving, enriching, validating, or deanonymizing Advertising IDs or commercial identity data.
- Visiting facilities, conducting surveillance, drone reconnaissance, tailgating, impersonation, badge misuse, or attempting physical access.
- Publishing, re-sharing, or misusing gathered information.

> [!warning] Public does not mean approved
> Publicly visible information can still be sensitive. M01 permits bounded observation and documentation only against approved classroom resources. It does not authorize students to interact with, test, validate, or collect from arbitrary real-world systems or people.

## Nominal Duration

**90 net instructional minutes**:

| Segment | Purpose | Method | Time |
|---|---|---|---:|
| Authorization and M01 boundary | Establish approved-resource and stop-work discipline | Briefing | 7 min |
| Research environment hygiene | Browser-neutral profile/session, account hygiene, privacy/anonymity/isolation | Concept + micro-demo | 8 min |
| Safe source strategy | Source reliability, observation versus inference, concise notes | Instructor demo | 8 min |
| URL parameters and no-click handling | Decode synthetic tracking and redirect parameters | Demo + mini observation | 5 min |
| Sensitive OSINT categories | Physical, social, ADINT, commercial data, breach exposure, access-pattern awareness | Conceptual discussion | 13 min |
| DNS and certificate transparency | Reduced DNS workflow, AXFR demonstration, CT observation | Guided hands-on/demo | 18 min |
| Public indexes and technology fingerprinting | Wappalyzer, BuiltWith, Shodan concepts | Instructor demo | 7 min |
| Safe Google operators | Search-operator mechanics and no-click evidence handling | Instructor demo | 8 min |
| Student evidence checkpoint | One concise DNS evidence note | Hands-on | 12 min |
| Review and handoff | Instructor checks and transition to M02/M03 | Debrief | 4 min |

Breaks, Day 2 transition control, and any cohort-specific adaptation are controlled by the POI.

## Prerequisites and Handoff

Students require M00 authorization, source-system, note-taking, evidence, screenshot, stop-work, Linux shell, and basic network terminology.

M01 hands off these habits to M02 and M03:

1. use the approved source system and approved resource list;
2. preserve exact source/action/observation values;
3. record limitations instead of inventing certainty;
4. avoid unapproved public-system interaction; and
5. identify when a result is sensitive enough to stop and ask for guidance.

M01 is a protected preceding activity on Day 2, but M02 and M03 remain operationally non-blocking. When a downstream activity would normally consume an M01 output, the instructor supplies the minimum approved context for the next module.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M01-LO-01** | Explain the scope and safety boundaries for public-source information gathering. | Given the course ROE and an approved classroom research subject. | Distinguishes approved passive research from prohibited private-person targeting, doxxing, harassment, intrusive scanning, credential misuse, sensitive collection, and physical/social-engineering activity. | Immediate-feedback response |
| **M01-LO-02** | Prepare a bounded research environment. | Given a student workstation and an approved browser. | Uses a dedicated research session/profile when directed, avoids personal account contamination, and explains the limits of privacy, anonymity, and isolation. | Instructor observation or self-check response |
| **M01-LO-03** | Use approved public sources to collect limited technical observations. | Given `zonetransfer.me`, approved commands, and instructor direction. | Performs bounded DNS and certificate-transparency checks, including the authorized AXFR demonstration where directed, without extending to unapproved domains or collecting sensitive personal data. | DNS/CT evidence note |
| **M01-LO-04** | Evaluate and document information quality. | Given collected observations. | Records source, query/action, observation, confidence, limitation, and next step while separating facts from assumptions. | Concise information-gathering note |
| **M01-LO-05** | Recognize high-risk information categories. | Given conceptual examples involving physical OSINT, social OSINT, ADINT, email discovery, breach exposure, search-result hunting, and physical-access adversary patterns. | Explains why these categories require stricter authorization and identifies when to stop, sanitize, or escalate. | Scenario-response check |

## Supporting Knowledge and Demonstrations

The following support the objectives but are not separate assessed performance requirements:

- browser purpose comparison across Chrome, Firefox, Brave, Tor Browser, Edge, Mullvad Browser, and Safari;
- cookies, fingerprinting, extensions, WebRTC, and User-Agent limitations;
- passive DNS history and passive web-path discovery concepts;
- technology fingerprinting with Wappalyzer, BuiltWith, and Shodan through an instructor-controlled example;
- public ad-library awareness without commercial data acquisition;
- breached-credential risk awareness through sanitized examples only;
- Google dorking terminology and search operators within approved-scope boundaries; and
- red-team terms such as hunting and loot, constrained to approved, evidence-controlled classroom meaning.

## Course and Program Mapping

| Relationship | Mapping |
|---|---|
| Primary course objective | [[../../00-course/course-objectives#CO-02\|CO-02]] — information gathering, validation, and communication |
| Reinforced course objective | [[../../00-course/course-objectives#CO-01\|CO-01]] — authorization, scope, source/target/path, evidence, and stop-work discipline |
| Required POI activity | `P1-M01-01` |
| Direct laboratory | None. M01 uses classroom demonstrations, approved public resources, and `zonetransfer.me` only. |
| Downstream relationship | [[02-modules/M02-file-transfers/00-module-overview\|M02]] and [[../M03-scanning-and-enumeration/00-module-overview\|M03]] consume the operating discipline; instructor briefs remain authoritative for exact downstream targets. |

## Completion Evidence

The instructor should be able to observe or review:

- a correct explanation of M01 authorization and excluded activity;
- a browser-neutral research-hygiene self-check;
- correct distinction between passive search, active interaction, and no-click handling;
- one DNS-focused evidence note using `zonetransfer.me` only;
- source/action/observation/limitation/confidence/next-step fields in the note;
- correct treatment of sensitive results as controlled evidence rather than unrestricted loot; and
- recognition that physical, social, ADINT, breach, and email-discovery material require explicit scope before operational use.

Observation states are formative: `Observed independently`, `Observed with support`, `Needs practice`, `Not observed`, or `Infrastructure prevented observation`.

## Release Dependencies

M01 is content-complete for structured review. Delivery approval still requires:

- final human inspection of imported source screenshots before `1.0.0` release;
- sanitization or replacement of any screenshots that expose people, badges, facilities, sensitive personal data, or breach records;
- validation of `zonetransfer.me` availability before delivery;
- confirmation that the classroom internet path permits DNS, search, and approved public-source access;
- instructor rehearsal of the AXFR demonstration and fallback prepared output;
- review of the converted Google search-operator quick reference before student export; and
- inspection of the generated student package to ensure raw PDF files are not included.

## Student Navigation

- [[02-modules/M01-information-gathering/02-student-notes|Student notes]]
- [[../../06-resources/shared-quick-reference/google-search-operators-safe-reference|Google search operators quick reference]]
- Use the presentation package supplied for the cohort.
- Follow instructor direction for any public-resource demonstration.
