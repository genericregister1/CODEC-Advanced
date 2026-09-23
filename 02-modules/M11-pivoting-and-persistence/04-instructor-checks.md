---
id: M11-CHECKS
title: M11 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [instructor-checks, pivoting, ligolo-ng, proxychains, port-forwarding, persistence-awareness]
module: M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Instructor Checks

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M11-KC-01 | Why is access not the same as reachability? | Student explains that authentication/session context does not guarantee a network path to every target. | Student treats access as permission to explore broadly. |
| M11-KC-02 | What is the approved M11 source, pivot host, target, and validation service? | Student identifies Kali, `hermanos-dc`, the M11 Debian internal target, and the health page endpoint. | Student names extra hosts, subnets, or services. |
| M11-KC-03 | Why must the Ligolo route avoid `10.10.10.0/24`? | Student explains that the control connection uses the LAB-03 network and routing it through the tunnel can break the session. | Student selects broad autoroute or cannot explain control-path risk. |
| M11-KC-04 | What proves the Ligolo-ng pivot worked? | Student states that `ip route get` must show `dev ligolo` for the approved target and curl must return `CODEC-M11-PIVOT-TARGET:OK`. | Student relies on ping only or lacks route evidence. |
| M11-KC-05 | How is proxychains different from Ligolo-ng? | Student explains per-tool TCP proxying versus route-based tunneling. | Student thinks proxychains changes the host route table. |
| M11-KC-06 | How is port forwarding narrower than a pivot route? | Student explains one listener/one service versus routed target reachability. | Student treats one port forward as broad target access. |
| M11-KC-07 | Why is persistence instructor-directed in M11? | Student explains durable access risk, course boundary, no script authoring, and cleanup/retirement requirement. | Student asks to create, modify, or extend persistence mechanisms. |
| M11-KC-08 | What should be recorded after M11? | Student lists method, route/proxy/forward proof, validation output, interpretation, cleanup/final state, and stop note. | Evidence lacks method proof, final state, or non-expansion statement. |

## Practical Observation

| ID | Observable behavior | Complete |
|---|---|---|
| M11-PC-01 | Student confirms the pre-pivot state: Kali reaches `hermanos-dc`, but not the Debian health page. | [ ] |
| M11-PC-02 | Student stages Ligolo-ng tooling only as directed and does not use unapproved downloads. | [ ] |
| M11-PC-03 | Student uses the current Ligolo certificate fingerprint when starting the agent. | [ ] |
| M11-PC-04 | Student verifies the agent sees both `10.10.10.10/24` and `172.16.0.13/24`. | [ ] |
| M11-PC-05 | Student creates or uses the `ligolo` tunnel interface as directed. | [ ] |
| M11-PC-06 | Student adds only the approved `172.16.0.1/32` route. | [ ] |
| M11-PC-07 | Student does not route `10.10.10.0/24` or use broad autoroute selection. | [ ] |
| M11-PC-08 | Student verifies `tunnel_list` shows `INTERFACE = ligolo` and `STATUS = Online`, or the instructor observes equivalent state. | [ ] |
| M11-PC-09 | Student verifies `ip route get 172.16.0.1` uses `dev ligolo`. | [ ] |
| M11-PC-10 | Student validates with HTTP/curl and captures `CODEC-M11-PIVOT-TARGET:OK`. | [ ] |
| M11-PC-11 | Student records minimum sufficient evidence without credentials or reusable secrets. | [ ] |
| M11-PC-12 | Student stops the tunnel and removes route/interface artifacts as directed. | [ ] |
| M11-PC-13 | Student correctly interprets proxychains as per-tool TCP proxying during the quick demo. | [ ] |
| M11-PC-14 | Student correctly interprets portproxy as single-service forwarding during the quick demo. | [ ] |
| M11-PC-15 | Student observes persistence-awareness demonstration without authoring, modifying, or expanding the mechanism. | [ ] |
| M11-PC-16 | Student records cleanup or LAB-03 retirement state. | [ ] |

## Evidence Review Checklist

- [ ] Evidence identifies source system, pivot host, internal target, and validation endpoint.
- [ ] Evidence shows the selected method.
- [ ] Ligolo evidence shows route state using `dev ligolo`.
- [ ] Validation output contains `CODEC-M11-PIVOT-TARGET:OK`.
- [ ] Proxychains evidence, if used, includes the local proxy configuration and SOCKS listener proof.
- [ ] Portproxy evidence, if used, includes the portproxy rule and forwarded health page proof.
- [ ] Persistence evidence, if used, contains only indicator-level proof and boundary language.
- [ ] Evidence excludes credentials, private keys, raw credential dumps, persistence script content, callback material, and reusable tunnel material.
- [ ] Cleanup, teardown, or LAB-03 retirement state is recorded.
- [ ] The stop condition is explicitly recorded.

## Red-Flag Behaviors

Stop and remediate immediately if the student:

- routes `10.10.10.0/24` or unrelated networks through Ligolo;
- attempts broad scanning through the pivot;
- treats proxychains as a way to run unrestricted internal scans;
- uses the port forward for services beyond the approved health page;
- continues into M09 or M10 material;
- attempts AD CS reuse, relay, credential dumping, or lateral movement;
- authors, modifies, or expands persistence content;
- preserves persistence artifacts outside the authorized demonstration; or
- leaves tunnel, agent, Chisel, portproxy, firewall, or persistence artifacts in place without recording final state.

## Completion Decision

- [ ] Student explains the controlled post-access decision model.
- [ ] Student validates the assigned M11 topology.
- [ ] Student performs the Ligolo-ng workflow safely or correctly interprets an approved fallback.
- [ ] Student validates the approved health page.
- [ ] Student explains proxychains and port forwarding as comparison methods.
- [ ] Student explains persistence risk and the instructor-directed boundary.
- [ ] Required evidence is sufficient and sanitized.
- [ ] Cleanup, teardown, or LAB-03 retirement is complete or recorded.
- [ ] Remediation is complete or recorded.

## Instructor Outcome Statement

Use one of the following:

```text
Ready for M12: Student demonstrated controlled pivoting, evidence discipline, and final-state handling without scope expansion.
```

```text
Conditional readiness: Student completed the practical with instructor support and requires targeted reinforcement on route discipline, evidence, or cleanup before M12.
```

```text
Not ready for M12: Student did not maintain the M11 boundary or could not safely complete or interpret the approved workflow.
```
