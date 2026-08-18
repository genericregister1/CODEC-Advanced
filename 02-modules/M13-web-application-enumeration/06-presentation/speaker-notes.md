---
id: PRES-M13-NOTES
title: M13 Presentation Speaker Notes
type: presentation-notes
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [presentation, speaker-notes, cadre-only]
module: M13
---

# M13 Presentation Speaker Notes

## title

Set the module as the web-enumeration bridge between Phase 2 scenario context and M14 vulnerability validation.

## operating-boundary

Restate that hands-on activity is LAB-05 only. M13 has no exploitation. Public demos require a named legal-scope target selected by cadre.

## module-output

Make the handoff packet tangible. Students should understand that M14 depends on the packet and that weak packets create wasted time during testing.

## workflow

Keep the sequence visible throughout the module. Refer back to it when students jump too quickly to payloads.

## route-health

Run the commands live. Do not proceed if the route or health check is wrong. Capture failure as a troubleshooting teachable moment.

## http-service-liveness

Connect this to the uploaded “alive domains” concept. Emphasize that LAB-05 replaces hostnames with local approved service/path validation.

## expected-surface

Reinforce that backend and database exposure are not student assumptions. If a cohort build exposes `:4000`, treat it as a validation issue unless intentionally enabled by cadre for debugging.

## domains-subdomains

Cover passive vs active techniques. Explain certificate transparency and liveness checks at a high level.

## public-target-control

Do not name targets in the repository. If using a live target, brief the legal scope and request-rate limits before showing commands.

## tech-id

Demonstrate `whatweb`, `curl -I`, DevTools Network, Sources, and Storage/Application tabs. Require evidence, not assertions.

## burp-purpose

Burp is the mandatory baseline. ZAP is optional and should not replace the required M13 handoff format.

## burp-flows

Have students browse deliberately, not randomly. If time is tight, prioritize login, authenticated state, vault, share, and redeem flows.

## input-inventory

Correct language: “candidate input,” “observed parameter,” “possible M14 relevance.” Avoid “vulnerable” until M14.

## endpoint-discovery

Explain why APIs can require methods and bodies that basic `ffuf` will not discover. Compare fuzz results against Burp history.

## screenshots

Treat screenshotting as enrichment. Do not allow optional screenshot tooling to consume core Burp time.

## automation-boundary

Make clear that automation frameworks are useful in professional contexts but too broad for this isolated local exercise.

## handoff-packet

Inspect at least one packet live or with a projected sanitized example. Show what “sufficient but not excessive” looks like.

## m14-connection

Transition to M14 by mapping packet sections to M14 activities: SQLi request, XSS field, auth/session observation, share/redeem path.

## closeout

Use these questions as the final practical check. Record remediation for students missing core evidence.
