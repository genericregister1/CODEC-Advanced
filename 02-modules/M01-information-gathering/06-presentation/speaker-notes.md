---
id: PRES-M01-NOTES
title: M01 Presentation Speaker Notes
type: presentation-notes
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-11
tags: [m01, presentation, speaker-notes]
module: M01
---

# M01 Presentation Speaker Notes

## title

**Timing:** 1 minute.

State that M01 is not a broad OSINT course. It teaches bounded public-source research, source reliability, and concise evidence. The practical output is one DNS-focused evidence note.

## boundary

**Timing:** 6 minutes.

Name the approved live domain: `zonetransfer.me`. Explain that public information can still be sensitive. Explicitly exclude private-person targeting, doxxing, harassment, credential attacks, breach-data use, public-system scanning, physical reconnaissance, and facility testing.

Ask: “What should you do if a public result appears to expose credentials or private data?” Expected answer: no-click, minimum sanitized metadata, stop/escalate.

## passive-active

**Timing:** 5 minutes.

Use a simple example: a search result page is passive enough for M01; clicking the result can create a web request to the destination and may be active. Do not make this a legal lecture; keep it practical.

## research-hygiene

**Timing:** 8 minutes.

Show browser-neutral profile/session discipline. Keep browser theory compressed. Profiles and containers isolate state, not identity. Incognito is not anonymity. Extensions, cookies, WebRTC, and fingerprinting are checklist risks.

Stop if any personal account, private inbox, saved password, or non-course identity appears on screen.

## evidence-model

**Timing:** 8 minutes.

Demonstrate one observation-vs-inference example. Emphasize that M01 evidence is not a target dossier. It is a compact note that can be reviewed and repeated.

## sensitive-categories

**Timing:** 13 minutes.

Cover physical OSINT, social OSINT, ADINT, email discovery, breach exposure, and physical-access adversary-pattern awareness conceptually. Use reviewed screenshots only. If raw screenshots are not sanitized, use verbal or synthetic examples.

ADINT boundary: public ad libraries can be discussed; commercial AdID/device identity data is risk/legal awareness only. Do not provide acquisition steps.

Physical-access pattern boundary: use the safe procedure “recognize clue, classify sensitivity, record minimal sanitized evidence, stop, escalate.” Do not provide entry tactics.

Breached credentials boundary: use placeholders only. No sources, tools, parsing, validation, or testing.

## dns-ct

**Timing:** 18 minutes.

Run or have students run the approved DNS subset against `zonetransfer.me`. Show AXFR only against the authorized training domain. If the public resource fails, use prepared output and record `Infrastructure prevented observation` where required.

Ensure students record resolver/source and limitations.

## search-public-indexes

**Timing:** 15 minutes total across search/index content.

First cover public index/technology fingerprinting as instructor-led awareness. Then demonstrate safe search operators using placeholders or approved domains. Define hunting and loot in the constrained course sense. Sensitive loot is not a prize; it is controlled evidence and a stop/escalation condition.

## student-activity

**Timing:** 12 minutes.

Observe students creating the DNS evidence note. Focus feedback on source/action/observation/interpretation/confidence/limitation. Do not require polished prose.

## handoff

**Timing:** 4 minutes.

State the transition: M02 and M03 provide their own exact context. Students should not infer transfer targets or scan targets from M01. Close with one quick check: “What is one thing M01 does not authorize?”
