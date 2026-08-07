---
id: PRES-M10-NOTES
title: M10 Presentation Speaker Notes
type: presentation-notes
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [presentation, speaker-notes, active-directory, ad-cs, esc1]
module: M10
---

# Speaker Notes

## title

Set the operational context. M10 is a two-part module: one controlled ESC1 practical and one briefing-level patch-state awareness block.

## objectives

Tie objectives to CO-11. Emphasize that M10 expands the attack-path model, but does not become an unrestricted exploit catalog.

## handoff

Use the M09-to-M10 distinction as the anchor. M09 dealt with exposed or forged material; M10 introduces newly issued authentication material.

## boundary

Read the exclusions clearly before any practical activity. Stop any student who proposes arbitrary identities, relay, CA/template modification, pivoting, persistence, or public PoC execution.

## certificate-identity

Keep PKI theory minimal. The student needs to understand that certificates can represent identity when accepted for authentication.

## esc-labels

Prevent terminology drift. ESC1 is a classification label and not a specific tool or guaranteed full CA compromise.

## esc1-properties

Require students to name all three properties before proceeding: authentication capability, requester-supplied identity, and low-privileged enrollment.

## lab-objects

Introduce these as course-control objects. Confirm that `j.pinkman` is optional and instructor-directed.

## validation-point

This is the key M10 business logic. Students must understand that the point is not password cracking, hash reuse, or M09 ticket forgery.

## workflow

Keep the workflow narrow and instructor-directed. Do not add resolved syntax to slides.

## placeholders

The placeholders must remain exact in student-facing material. Resolved values belong only in live instruction or cadre-controlled rehearsal notes.

## evidence

Evidence must prove identity context and stop boundary. It must not preserve reusable authentication material.

## part2

Explain why noPac and similar famous exploits are not forced into a patched Server 2022 lab. A patched lab is a teaching outcome, not a failure.

## patch-model

Walk through one current example using the field model. Do not read PoC code or execute exploit tooling.

## examples

Refresh the examples before delivery. LegacyHive or similar cases may require uncertainty language if vendor/CVE lifecycle is incomplete.

## method-selection

Use this slide to compare M06 through M11. The goal is method classification and boundary discipline.

## handoff-m11

Make the transition explicit. M11 owns controlled pivoting, tunneling, persistence awareness, cleanup, restoration, and final-state decisions.

## summary

Close with the identity-control-plane message and immediate-feedback checks from `04-instructor-checks.md`.
