---
id: PRES-M11-NOTES
title: M11 Presentation Speaker Notes
type: presentation-notes
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [presentation, speaker-notes, pivoting, persistence-awareness]
module: M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Presentation Speaker Notes

## title

Set the context: this is the closing LAB-03 module. It is not broad post-exploitation. It is controlled reachability, evidence, and final state.

## objectives

Emphasize the two-hour allocation. Ligolo-ng is the only required student-follow practical. Proxychains, portproxy, and persistence are quick instructor demonstrations or compressed discussion when time is tight.

## boundary

Restate exclusions explicitly. Watch for students who assume that a tunnel authorizes scanning or lateral movement. Stop that framing immediately.

## m10-handoff

Use this as the operational transition from AD CS and patch-state awareness to reachability. M10 stops before M11 begins. Do not let the cohort reopen certificate workflows.

## access-reachability

Draw the path on the board. Ask students to identify source, pivot host, internal target, approved service, and stop condition before any commands.

## topology

Use the exact lab values in live instruction. Confirm the pre-pivot state: Kali reaches the DC, DC reaches Debian, Kali cannot directly reach Debian.

## methods

Keep this comparison high signal. Ligolo changes routing. Proxychains changes how selected tools open TCP connections. Port forwarding exposes one selected service.

## ligolo-model

Explain that the control connection and routed target traffic are different concerns. This prepares students for the route discipline slide.

## ligolo-route-discipline

Critical teaching point: do not route `10.10.10.0/24`. Use the proven `172.16.0.1/32` path. Validate with HTTP/curl, not ping.

## proxychains

If live time is short, use captured output. Mention that Nmap through proxychains can mislead with `filtered` results. Curl is the proof.

## port-forwarding

Use the single-service model. Make students explain why the browser/curl URL points at the DC listener while the actual service is behind it.

## comparison

Ask students to pick methods for one-service validation versus routed access. Reinforce smallest sufficient method.

## persistence-awareness

Frame as risk and reporting. Do not teach real persistence tradecraft. Demo only if authorized and final-state handling is clear.

## persistence-boundary

Read the hard rules. If students follow along, only with approved artifact hosted through shared Gitea and only when time permits. Repository source remains placeholders only.

## evidence

Review what to record and what not to paste. Route/proxy/forward proof plus the health page is enough for M11.

## cleanup

Treat cleanup as part of the graded behavior. The module closes LAB-03, so cleanup or retirement state must be explicit.

## summary

Close with the final phrase: reachability, authorization, evidence, stop conditions.
