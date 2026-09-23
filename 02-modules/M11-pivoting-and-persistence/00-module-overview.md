---
id: M11-OVERVIEW
title: M11 — Pivoting and Persistence
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-22
tags: [pivoting, proxychains, ligolo-ng, port-forwarding, persistence-awareness, lab-03]
module: M11
phase: phase-1
capability_area: pivoting-and-post-access-control
optional: false
duration_minutes: 120
concept_minutes: 45
demonstration_practice_minutes: 75
delivery_segments_minutes: [15, 20, 45, 15, 15, 10]
primary_course_objective: CO-12
reinforced_course_objectives: [CO-01, CO-02, CO-10, CO-11]
course_objectives: [CO-12, CO-01, CO-02, CO-10, CO-11]
poi_activities: [P1-M11-01, P1-M11-LAB]
labs: [LAB-03]
prerequisites: [M00, M02, M03, M05, M06, M07, M08, M09, M10]
enables: [M12, P2-OPS]
module_objectives: [M11-LO-01, M11-LO-02, M11-LO-03, M11-LO-04, M11-LO-05, M11-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 — Pivoting and Persistence

## Purpose

M11 closes the LAB-03 Active Directory progression by teaching controlled post-access reachability. Students have already worked through initial access, enumeration, post-compromise attacks, domain-compromise paths, and additional AD attack paths. M11 shifts the question from "what access exists" to "what approved target can be reached, through what approved path, with what evidence, and where does the activity stop."

The required practical workflow is a single-hop, route-based Ligolo-ng pivot from the Kali source system through `hermanos-dc` to the internal-only Debian M11 target. Proxychains through Chisel reverse SOCKS and Windows `netsh interface portproxy` are included as instructor quick demonstrations to compare per-tool proxying and single-service forwarding against route-based pivoting. Persistence is included only as awareness and, when authorized, a short instructor-led demonstration.

M11 is not a broad post-exploitation module. It is a controlled reachability, evidence, cleanup, and final-state module.

## Operational Relevance

Post-access work can quickly become uncontrolled if students treat a new path as expanded authorization. M11 deliberately constrains the model. A pivot, proxy, route, or forward can make a previously unreachable service reachable, but it does not authorize broad scanning, arbitrary lateral movement, credential dumping, relay, AD CS reuse, stealth, evasion, data collection, or persistence expansion.

The professional skill is not simply starting a tunnel. The professional skill is selecting the smallest approved reachability method, validating it safely, documenting the result, tearing it down, and leaving a defensible final state.

## Scope

### Required capability

- Explain the difference between access, reachability, pivoting, proxying, routing, forwarding, validation, and stop conditions.
- Confirm the LAB-03 M11 topology and baseline state.
- Establish a single-hop Ligolo-ng route-based pivot through `hermanos-dc` to the approved Debian target.
- Add only the approved route for `172.16.0.1/32` and avoid routing the Ligolo control network.
- Validate pivoted reachability with HTTP/curl against `http://172.16.0.1/health.txt`.
- Preserve evidence that shows the route uses `dev ligolo` and the target returns `CODEC-M11-PIVOT-TARGET:OK`.
- Explain proxychains as per-tool TCP proxying and why proxychains is not route-based pivoting.
- Observe a proxychains/Chisel reverse SOCKS demonstration, when time permits.
- Observe a single-service Windows portproxy demonstration, when time permits.
- Explain persistence as durable access risk and describe why the course restricts it.
- Observe one instructor-led persistence-awareness demonstration only when explicitly authorized.
- Record teardown, cleanup, or LAB-03 retirement status.

### Explicit exclusions

- Credential dumping, password-hash extraction, Kerberos ticket extraction, and `NTDS.dit` workflows.
- AD CS reuse, certificate requests, template modification, CA modification, coercion, or relay.
- Broad internal scanning or unrestricted enumeration through the pivot.
- Unapproved lateral movement or testing additional internal hosts.
- Data exfiltration, arbitrary file collection, or sensitive-data hunting.
- Stealth, evasion, obfuscation, covert persistence, or bypass methodology.
- Multi-hop pivoting as a required student task.
- Student-authored persistence scripts.
- Student-created arbitrary users, scheduled tasks, registry entries, services, startup items, or durable access mechanisms.
- Reusing any persistence demonstration to regain access or continue operations.

## Nominal Duration

**120 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M11-01` | M10 handoff, pivoting mental model, topology, method comparison, persistence boundary | 45 min |
| `P1-M11-LAB` | Ligolo-ng guided practical, evidence capture, quick proxychains and portproxy demonstrations, persistence-awareness overview/demo, cleanup and checks | 75 min |

Breaks, Phase 1 readiness review, LAB-03 final-state handling, and M12 transition management are controlled outside the M11 allocation by the POI.

## Time Compression Model

M11 is intentionally compressed to fit two hours. Preserve the following order under schedule pressure:

1. Operating boundary and method-selection model.
2. LAB-03 M11 topology validation.
3. Ligolo-ng guided student practical.
4. Evidence and teardown.
5. Proxychains and portproxy instructor quick demonstrations.
6. Persistence-awareness theory and optional quick instructor demonstration.

If time is short, proxychains, portproxy, and student follow-along for the persistence demonstration are reduced before the Ligolo-ng workflow.

## Prerequisites and Handoff

Students require:

- M00 authorization, source-system, evidence, and stop-work discipline;
- M02 file-transfer and tool-staging discipline;
- M03 network and service-validation discipline;
- M05 Active Directory mental model;
- M06 initial-access context;
- M07 post-compromise enumeration context;
- M08 post-compromise attack boundaries;
- M09 domain-compromise sensitivity and restoration framing; and
- M10 additional attack-path boundary, especially the rule that AD CS reuse stops before M11.

The M10-to-M11 handoff should establish:

1. M10 has stopped before pivoting or persistence.
2. LAB-03 remains isolated and under instructor control.
3. Students understand that operational paths are now evaluated by reachability, authorization, evidence, and stop condition.
4. The approved M11 target is the internal-only Debian health endpoint, not the whole internal subnet.
5. The default practical method is Ligolo-ng single-hop pivoting.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M11-LO-01** | Explain the controlled post-access operating model. | Given the M06–M10 LAB-03 progression, source-system rules, and M11 boundaries. | Distinguishes access from reachability; defines pivot, proxy, route, forward, validation, evidence, cleanup, and stop condition; and explains why a working pivot does not expand authorization. | Instructor questioning and student decision notes |
| **M11-LO-02** | Validate the approved M11 topology and starting condition. | Given Kali, `hermanos-dc`, and the M11 Debian target. | Confirms Kali can reach `hermanos-dc`, `hermanos-dc` can reach the Debian target, and Kali cannot directly reach the Debian target before the pivot. | Topology validation output |
| **M11-LO-03** | Establish and validate the approved Ligolo-ng route-based pivot. | Given the validated LAB-03 topology, approved credentials, Ligolo-ng tooling, and instructor direction. | Starts the proxy, connects the approved agent, binds the session to `ligolo`, adds only the approved `172.16.0.1/32` route, verifies `tunnel_list` and `ip route get`, and validates the health endpoint with curl. | Ligolo session state, route state, and health page output |
| **M11-LO-04** | Compare route-based pivoting, per-tool proxying, and single-service forwarding. | Given Ligolo-ng, proxychains/Chisel, and Windows portproxy demonstrations. | Explains which method changes routing, which method changes a tool's TCP connection path, which method forwards one service, and what evidence proves each method. | Method-comparison response and demo evidence |
| **M11-LO-05** | Explain persistence risk and the M11 demonstration boundary. | Given course policy, LAB-03 closure context, and instructor demonstration framing. | Defines persistence as durable access risk; explains why students do not write, modify, or expand persistence scripts; and states the required evidence and cleanup/retirement handling. | Persistence-awareness check and evidence record |
| **M11-LO-06** | Record sufficient evidence and final state. | Given a successful, failed, or fallback M11 workflow. | Records source, pivot host, target, method, route/proxy/forward proof, validation result, interpretation, cleanup or retirement note, and stop condition without exposing secrets or reusable artifacts. | M11 evidence record |

## Course and Program Mapping

| Relationship | Mapping |
|---|---|
| Primary course objective | [[../../00-course/course-objectives#CO-12 — Pivoting, Cleanup, and Restoration\|CO-12]] — introductory pivoting, persistence principles, cleanup, and restoration |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01\|CO-01]] authorization/safety; [[../../00-course/course-objectives#CO-02\|CO-02]] evidence discipline; [[../../00-course/course-objectives#CO-10\|CO-10]] domain-compromise sensitivity; [[../../00-course/course-objectives#CO-11\|CO-11]] additional AD attack boundaries |
| Required POI activities | `P1-M11-01`; `P1-M11-LAB` |
| Direct laboratory | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 — Play Ground]] |

## Downstream Enablement

M11 directly supports:

- M12 independent full-mission planning by establishing how students reason about reachability and final state;
- Phase 2 operational planning by enforcing smallest-sufficient pivoting, evidence, and cleanup discipline; and
- reporting quality by teaching non-expansion language for pivoted access and persistence risk.

M11 ends LAB-03. Any persistence artifact is removed or the lab is retired according to instructor direction.

## Completion Criteria

A student completes M11 when the instructor confirms that the student can:

- state the M11 authorization boundary;
- explain access versus reachability;
- validate the approved LAB-03 M11 topology;
- complete the Ligolo-ng single-hop validation or correctly interpret a supported fallback;
- record evidence showing route/proxy/forward method and target result;
- explain proxychains and portproxy at comparison level;
- explain persistence risk without expanding it into technique execution;
- record cleanup, teardown, or LAB-03 retirement state; and
- stop without expanding into excluded post-exploitation activity.

## Student Navigation

- [[02-modules/M11-pivoting-and-persistence/02-student-notes|Student notes]]
- [[03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 quick reference]] as directed by the instructor
- M11 presentation package supplied for the cohort
