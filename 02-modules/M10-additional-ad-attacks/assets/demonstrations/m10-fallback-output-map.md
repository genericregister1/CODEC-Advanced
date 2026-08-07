---
id: M10-FALLBACK-OUTPUT-MAP
title: M10 Fallback Output Map
type: demonstration-asset
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [fallback, output-map, active-directory, ad-cs, esc1]
module: M10
---

# M10 Fallback Output Map

Use this map when live LAB-03 execution is unavailable, fragile, or unsuitable during delivery. The fallback preserves the learning outcome without publishing operational syntax or reusable authentication material.

## ESC1 Fallback Sequence

| Placeholder | Sanitized evidence category | Expected student interpretation |
|---|---|---|
| `<PLACEHOLDER - CONFIRM M10 CERT REQUESTER CONTEXT>` | Output showing the requester context as `m10.certuser` | The requester is the account performing the certificate workflow and is not the requested identity |
| `<PLACEHOLDER - ENUMERATE OR DISPLAY CODEC-M10-USERAUTH TEMPLATE>` | Template summary showing authentication capability, requester-supplied identity, enrollment through `CODEC-M10-Cert-Enrollers`, and no approval/signature requirement in the lab workflow | The template meets the three ESC1 risk properties used in M10 |
| `<PLACEHOLDER - REQUEST CERTIFICATE FOR APPROVED IDENTITY>` | Certificate-request result category showing success, pending, denied, or supported failure | The CA/template decision determines whether new identity material is issued |
| `<PLACEHOLDER - AUTHENTICATE USING ISSUED CERTIFICATE MATERIAL>` | Authentication-result category showing the represented identity context or controlled failure | The issued material can represent the requested identity if the workflow succeeds |
| `<PLACEHOLDER - APPROVED G.FRING VALIDATION ACTION>` | Approved validation-result category with identity-context proof | The proof is sufficient only when it shows the approved identity context, not just command completion |
| `<PLACEHOLDER - OPTIONAL J.PINKMAN COMPARISON DEMONSTRATION>` | Optional comparison-result category | The risk is not tied to one specific account; it is tied to identity selection through the template |

## Supported Failure Interpretation

A failure can still satisfy the lesson if students can explain:

- which prerequisite failed;
- whether the failure came from account, template, CA, mapping, hardening, or connectivity state;
- what evidence supports the interpretation;
- why weakening the lab is not authorized; and
- where the module stops.

## Part 2 Fallback

For the patch-state briefing, use advisory excerpts or instructor-prepared summaries only. Do not use public PoC repositories or exploit traces.

Required interpretation fields:

| Field | Expected student answer |
|---|---|
| Case | CVE or public name |
| Component | Product, service, protocol, or feature |
| Exposure | Network, local, physical, authenticated, unauthenticated, or unclear |
| Prerequisite | Version, role, service state, hardening state, mapping state, or access condition |
| Impact | RCE, EoP, DoS, bypass, spoofing, information disclosure, or other |
| Patch or mitigation | Update, enforcement, policy, configuration, service control, or compensating control |
| Safe evidence | Advisory review, version check, configuration review, event/log review, or instructor observation |
| Boundary | Reference only, briefing only, optional triage, or excluded |

## Prohibited Fallback Material

Do not use fallback material that includes:

- private keys;
- PFX contents;
- raw certificate blobs;
- reusable tokens or tickets;
- hashes or credentials;
- public exploit code;
- exploit command lines;
- relay/coercion sequences;
- persistence logic; or
- pivoting/tunneling workflow.
