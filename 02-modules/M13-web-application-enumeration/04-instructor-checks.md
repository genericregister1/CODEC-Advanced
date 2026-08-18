---
id: M13-CHECKS
title: M13 Instructor Checks
type: instructor-checks
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [web-security, instructor-checks, lab-05, web-enumeration]
module: M13
labs: [LAB-05]
---

# M13 Instructor Checks

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M13-KC-01 | What must be confirmed before web enumeration begins? | LAB-05 scope, `10.10.9.10`, source route, application health, enumeration-only boundary | Student starts tool execution without route or scope confirmation |
| M13-KC-02 | What is the approved student-facing application path? | `http://10.10.9.10:8080/` and `/api` through the same frontend path | Student attempts direct backend or database access |
| M13-KC-03 | How does LAB-05 replace “alive domains” in the practical exercise? | LAB-05 has no DNS/subdomains; students validate alive HTTP services and paths | Student expects DNS enumeration inside LAB-05 |
| M13-KC-04 | When may public domain/subdomain discovery be demonstrated? | Only when cadre names a legal-scope target and supervises the activity | Student proposes scanning arbitrary company domains |
| M13-KC-05 | Why is Burp mandatory for M13? | M14 needs captured requests, input points, session observations, and flow evidence | Student relies only on browser screenshots or tool output |
| M13-KC-06 | What is the difference between an observation and a vulnerability? | Observations are clues; M14 validates security impact | Student calls a header/tool result a confirmed finding |
| M13-KC-07 | What should the M13 handoff packet contain? | Route, services, technology, Burp flows, endpoints, inputs, sessions, candidate M14 areas, assumptions | Packet lacks request evidence or contains unverified conclusions |
| M13-KC-08 | Which automation is excluded from hands-on LAB-05 work? | broad recon frameworks, nuclei templates, aggressive fuzzing, unsupervised public recon | Student wants to run broad automation against the local or public target |

## Practical Observation

| ID | Observable behavior | Complete |
|---|---|---|
| M13-PC-01 | Confirms LAB-05 route and application health before enumeration. | [ ] |
| M13-PC-02 | Creates a clean M13 workspace and saves source-state/health-check evidence. | [ ] |
| M13-PC-03 | Performs bounded HTTP service validation against `10.10.9.10`. | [ ] |
| M13-PC-04 | Explains domain/subdomain discovery and liveness validation without scanning arbitrary public targets. | [ ] |
| M13-PC-05 | Identifies technology clues using at least two evidence sources. | [ ] |
| M13-PC-06 | Configures Burp Suite and captures representative application flows. | [ ] |
| M13-PC-07 | Produces a preliminary endpoint and parameter inventory. | [ ] |
| M13-PC-08 | Runs or interprets bounded endpoint discovery using the approved wordlist. | [ ] |
| M13-PC-09 | Avoids exploitation, payload testing, direct database access, and spoiler leakage. | [ ] |
| M13-PC-10 | Produces an M14-ready handoff packet with evidence references and unresolved assumptions. | [ ] |

## Handoff Packet Review

| Packet section | Complete indicators | Remediation trigger |
|---|---|---|
| Scope and route | Target, source, route evidence, health check | Missing target or route evidence |
| Responsive services | Useful `nmap`/`curl`/browser evidence | Tool output pasted without interpretation |
| Technology fingerprint | Evidence-backed frontend/backend/server/API observations | One unsupported tool label only |
| Burp flows | Representative request/response captures for key workflows | No raw HTTP evidence or no authenticated flow |
| Endpoint inventory | Method/path/input/auth observations | Full answer copied without discovery evidence |
| Session/state observations | Notes about cookies/storage/auth state without exploitation | Student attempts to steal/reuse tokens |
| Candidate M14 areas | SQLi/XSS/auth/IDOR candidates stated as candidates only | Student states unvalidated findings |
| Assumptions | Open questions and limits are explicit | Unsupported certainty or missing limitations |

## Red Flags

Stop or redirect immediately if a student:

- routes traffic to any system outside the approved LAB-05 target during hands-on practical work;
- runs public subdomain/domain discovery without explicit cadre authorization;
- substitutes their own public target for a cadre-selected demonstration target;
- attempts SQLi, XSS payloads, IDOR enumeration, auth attacks, or other exploitation during M13;
- attempts to expose or directly connect to MySQL from Kali;
- runs broad recon frameworks or nuclei-style scans as hands-on work;
- records seed credentials, seed share codes, or answer-key values in student-facing notes; or
- retains unnecessary session material, dummy credentials, or captured traffic after cleanup direction.

## Completion Decision

- [ ] LAB-05 route and target health were confirmed.
- [ ] HTTP service and liveness validation were performed safely.
- [ ] Domain/subdomain liveness concepts were explained with authorization boundaries.
- [ ] Technology fingerprinting was evidence-backed.
- [ ] Burp application flows were captured and interpreted.
- [ ] Bounded endpoint discovery was performed or interpreted correctly.
- [ ] M13 handoff packet is complete enough to start M14.
- [ ] Required evidence is sufficient and not excessive.
- [ ] No exploitation or public-scope violation occurred.
- [ ] Remediation is complete or recorded.
