---
id: M13-OVERVIEW
title: M13 — Web Application Enumeration
type: module-overview
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-18
tags: [web-security, web-enumeration, http, burp-suite, lab-05, failsafe]
module: M13
phase: phase-2-embedded
capability_area: web-security
optional: false
duration_minutes: 240
concept_minutes: 95
demonstration_practice_minutes: 145
delivery_segments_minutes: [20, 40, 35, 35, 55, 35, 20]
primary_course_objective: CO-14
reinforced_course_objectives: [CO-01, CO-02, CO-03]
course_objectives: [CO-14, CO-01, CO-02, CO-03]
poi_activities: [P2-M13-01]
labs: [LAB-05]
prerequisites: [M00, M01, M02, M03]
enables: [M14, P2-OPS, P2-REPORT]
module_objectives: [M13-LO-01, M13-LO-02, M13-LO-03, M13-LO-04, M13-LO-05, M13-LO-06]
lab_dependency_status: approved-for-m13
lab_dependency_note: LAB-05 FailSafe on Debian 12 is the approved M13 environment and provides the direct handoff into M14.
---

# M13 — Web Application Enumeration

## Purpose

M13 introduces a disciplined web-application enumeration workflow during the Phase 2 instructional pause. Students confirm the authorized LAB-05 route, identify reachable HTTP services, fingerprint the application stack, map browser and API behavior through Burp Suite, discover bounded content and API paths, and prepare a structured handoff packet for M14 vulnerability validation.

The module is deliberately positioned before exploitation. Its purpose is to build the evidence, request captures, endpoint inventory, and input-point map that M14 uses for SQL injection, XSS, authentication weakness validation, and IDOR testing.

## Operational Relevance

Professional web testing starts with reliable application understanding. A tester who cannot explain what is reachable, how requests are formed, what technologies are exposed, which inputs exist, how sessions behave, and where evidence came from is not ready to validate vulnerabilities. M13 builds that baseline in an isolated lab and introduces real-world domain/subdomain liveness concepts under strict authorization boundaries.

## Scope

### Required capability

- Confirm the authorized LAB-05 target, source route, and health state before enumeration.
- Enumerate HTTP service exposure from Kali to `10.10.9.10` without relying on Internet, DNS, gateway, or direct database access.
- Identify responsive web service behavior using `nmap`, `curl`, browser checks, and optional `httpx` or `httprobe` demonstration.
- Explain domain and subdomain discovery, and observe a cadre-selected legal-scope demonstration when a public bug-bounty target is explicitly approved.
- Identify web technologies and response clues with `curl`, browser DevTools, `whatweb`, headers, page content, JavaScript bundles, and response formats.
- Configure Burp Suite as the mandatory intercepting proxy for the module.
- Capture and interpret request/response flows for registration, login, authenticated navigation, vault interaction, share creation, share redemption, and logout.
- Perform bounded content/API endpoint discovery with `ffuf` and approved Kali/SecLists wordlists.
- Use screenshots as optional evidence enrichment, not as a primary assessment gate.
- Produce a structured M13 handoff packet for M14 containing endpoint inventory, request captures, input points, session observations, and unresolved assumptions.

### Explicit exclusions

- Exploiting SQL injection, XSS, authentication weaknesses, IDOR, command injection, file upload, XXE, or other vulnerabilities; those belong to M14 when authorized.
- Testing any public or third-party target unless the cadre names the target, confirms program authorization, defines scope, and supervises the demonstration.
- Running broad Internet reconnaissance, active scanning, aggressive fuzzing, nuclei templates, reconFTW, Osmedeus, rengine, or similar automation frameworks as hands-on LAB-05 activity.
- Adding DNS, gateway, NAT, bridged networking, or Internet access to LAB-05 final delivery state.
- Direct student access to backend `:4000` or MySQL `:3306`; student enumeration uses `http://10.10.9.10:8080/` and `/api` through the approved frontend path.
- Publishing seed credentials, seed share codes, full answer keys, or complete expected endpoint maps in student-facing material.
- Treating a discovered path, header, or tool label as a confirmed vulnerability without later M14 validation.

## Nominal Duration

**240 net instructional minutes**:

| Segment | Purpose | Time |
|---|---|---:|
| Opening and operating boundary | LAB-05 scope, source route, enumeration-only boundary, evidence model | 20 min |
| HTTP service and liveness validation | Port/service checks, headers, titles, local “alive service” workflow | 40 min |
| Domain/subdomain and alive-domain concepts | Conceptual workflow plus cadre-selected legal-scope demonstration | 35 min |
| Technology identification | `whatweb`, headers, browser DevTools, response clues, stack notes | 35 min |
| Burp Suite application mapping | Proxy setup, scope, browsing flows, request/response capture, input inventory | 55 min |
| Content/API discovery and optional screenshots | `ffuf`, wordlists, status-code triage, optional screenshotting | 35 min |
| Handoff packet and instructor checks | M13 evidence package, M14 transfer, remediation notes | 20 min |

Breaks, scenario pause/resume handling, and daily closeout remain controlled by the POI.

## Prerequisites and Handoff

Students require:

- M00 authorization, stop-work, evidence, and workstation discipline;
- M01 information-source discipline and legal research boundaries;
- M02 file and artifact hygiene; and
- M03 network/service enumeration and evidence interpretation.

M13 produces the required M13-to-M14 handoff. At minimum, the packet should contain:

1. confirmed LAB-05 application URL and health check;
2. source route and interface evidence from Kali;
3. responsive service and header evidence;
4. technology fingerprint and supporting evidence;
5. Burp request/response captures for login, register, vault, share, redeem, and logout flows;
6. endpoint and parameter inventory;
7. session/cookie observations without exploitation;
8. candidate input points for later M14 validation; and
9. unresolved assumptions or constraints.

M13 owns discovery, proxy familiarity, endpoint identification, request capture, and handoff quality. M14 owns vulnerability testing, exploitation impact validation, evidence quality for findings, and remediation discussion.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M13-LO-01** | Confirm the authorized web-enumeration boundary. | Given LAB-05 topology, source Kali host, and target URL. | Verifies target, route, health, scope, no public target use, and enumeration-only boundary before testing. | Source-state and health-check record |
| **M13-LO-02** | Enumerate responsive HTTP services safely. | Given the LAB-05 target and approved service tools. | Identifies reachable web service exposure, expected closed/internal services, headers, titles, and status behavior without expanding scope. | `nmap`, `curl`, or browser evidence |
| **M13-LO-03** | Explain domain/subdomain discovery and liveness validation. | Given conceptual workflows and any cadre-approved legal-scope demonstration target. | Distinguishes passive collection, active discovery, liveness checks, legal authorization, and why LAB-05 uses local service validation instead. | Concept explanation and optional demo observation |
| **M13-LO-04** | Identify application technologies and response clues. | Given the FailSafe application, browser DevTools, and approved fingerprinting tools. | Records server, framework, frontend, API, JavaScript, header, and response-format clues with supporting evidence. | Technology fingerprint notes |
| **M13-LO-05** | Map application flows through Burp Suite. | Given a browser configured through Burp and the FailSafe app. | Captures and explains relevant request/response flows, inputs, headers, cookies/tokens, and state transitions without exploitation. | Burp history exports or request captures |
| **M13-LO-06** | Produce an M14-ready web enumeration handoff packet. | Given service, technology, flow, endpoint, and input observations. | Produces a concise packet that supports M14 testing while avoiding spoilers, secrets, excessive data, and unsupported findings. | Handoff packet and instructor review |

## Course and Program Mapping

| Relationship | Mapping |
|---|---|
| Primary course objective | [[../../00-course/course-objectives#CO-14\|CO-14]] — enumerate web applications and associated assets |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01\|CO-01]] authorization/safety; [[../../00-course/course-objectives#CO-02\|CO-02]] research/evidence; [[../../00-course/course-objectives#CO-03\|CO-03]] host and service enumeration |
| Required POI activity | `P2-M13-01` |
| Direct laboratory | [[../../03-labs/LAB-05-web-app/02-quick-reference\|LAB-05 — Web Application]] |
| Downstream module | [[../M14-find-and-exploit-common-web-vulnerabilities/00-module-overview\|M14 — Find & Exploit Common Web Vulnerabilities]] |

## Completion Evidence

The instructor should be able to observe or review:

- route and health-check evidence for LAB-05;
- bounded HTTP service enumeration;
- conceptual understanding of domain/subdomain discovery and liveness validation;
- technology fingerprint and response interpretation;
- Burp-captured application flows and input points;
- bounded endpoint discovery notes; and
- an M14-ready handoff packet.

Observation states are formative: `Observed independently`, `Observed with support`, `Needs practice`, `Not observed`, or `Infrastructure prevented observation`.

The M13 handoff packet is a required practical activity artifact for the course evidence model. It is not a separate numeric grade or independent pass/fail gate; it supports instructor observation, remediation, M14 readiness, and later Phase 2 reporting.

## Release Dependencies

M13 is content-complete for structured review. Delivery approval still requires:

- technical rehearsal against the final LAB-05 VM and current Kali toolset;
- confirming exact `whatweb`, `ffuf`, Burp, `httpx`, and optional `gowitness` behavior on the final course build;
- cadre selection and authorization review for any live bug-bounty-scope demonstration target;
- final validation that student exports do not contain seed credentials, seed share codes, exact answer keys, or cadre-only endpoint maps; and
- presentation build/export verification.

## Student Navigation

- [[02-modules/M13-web-application-enumeration/02-student-notes|Student notes]]
- [[../../03-labs/LAB-05-web-app/02-quick-reference|LAB-05 student quick reference]]
- Use the presentation package supplied for the cohort.
