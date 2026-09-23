---
id: PRES-M08-NOTES
title: M08 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-31
tags: [presentation, active-directory, instructor]
module: M08
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# M08 Speaker Notes

## title

Set the tone: M08 is the practical bridge from M07 enumeration to M09 domain-compromise depth. Emphasize LAB-03 only, instructor demonstration first, student individual follow, evidence discipline, and no evasion.

## boundary

Explain the module transition. M06 produced initial access or credential context. M07 produced a fact base. M08 validates selected attack families. M09 owns deeper domain compromise. Ask students to state the source system, target set, and current credential/material context.

## decision-model

Use this slide before any tool execution. Every technique must answer a question. This model reduces tool-chasing and makes partial results useful. Reinforce that a result without interpretation is not evidence.

## pass-password

Demonstrate pass-the-password first. Correctly frame `Pwn3d!` as an administrative-access indicator within NXC output. Students should record account context, target, result, and interpretation. Watch for local/domain identity confusion.

## pass-hash

Connect the slide to the NTLM explanation in student notes. Keep it conceptual; do not expand placeholders beyond approved course material. Stress that pass-the-hash is credential reuse, not automatic privilege escalation.

## sam-lsa-lsass

Use the simple three-line model. Students do not need deep Windows internals. They need to recognize that SAM, LSA, and LSASS are different places/process contexts and that output from them requires sensitive handling.

## dumping-cracking

Lead the approved secretsdump/NXC and hash-cracking workflow. Use fallback files if tool or input issues consume time. Ask students why cracking can fail and what evidence is still useful.

## kerberoasting

Show the SPN-to-ticket-to-cracking path. Point out that the lab intentionally demonstrates a privileged service-account risk. Stop the discussion before M09 follow-through. Mitigation depth is brief: strong random passwords, least privilege, and managed service-account awareness.

## token-impersonation

Explain the controlled session condition before loading Incognito. Students should understand that token availability is dynamic. The `ehrmantraut` proof is bounded: create or validate the account as a Backup Operators member, record it as the M09 handoff state, and reset only when directed or when M09 will not continue from the same lab state.

## lnk-attacks

Stress listener timing, share placement, and controlled trigger. This is not social engineering. It is a file-triggered authentication demonstration inside the student’s own isolated lab.

## gpp-mimikatz

GPP `cPassword` is awareness only. For Mimikatz, say explicitly that the lab is intentionally weakened and that bypass/evasion is excluded. If the tool fails due to protection, do not troubleshoot with bypass methods; use fallback output and explain detection.

## strategy-handoff

Close with the handoff fields. Require students to state what was proven and not proven. Approve M09 transition only when evidence is organized and reset/cleanup status is known.
